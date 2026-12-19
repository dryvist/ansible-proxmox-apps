"""Pull-request data stays in the shared report list and renderer."""

from pathlib import Path

import yaml

from metric_scale_support import _render, expected_mark, metric_scale, no_value_mark

ROOT = Path(__file__).resolve().parents[1]
PLAYBOOK = ROOT / "playbooks/status-post.yml"
GITHUB_TOKENS_TASKS = ROOT / "playbooks/tasks/status-post-github-tokens.yml"
WRAPPER = ROOT / "playbooks/pr-status-post.yml"
TEMPLATE = ROOT / "playbooks/templates/status-post-message.j2"
REPORTS = ROOT / "playbooks/vars/status-posts.yml"

TOKEN_MARKERS = (
    "pr_status_bao_token",
    "pr_status_env_token",
    "pr_status_github_minted_tokens",
    "pr_status_github_tokens",
    "pr_status_github_mint_results",
)


def _tasks():
    """The playbook's tasks with its import_tasks expansion in place.

    The GitHub census token tasks live in their own file, imported with
    import_tasks (which inlines them at their import point, unlike the
    include_tasks load of tasks/load-metric-scale.yml).
    """
    play = yaml.safe_load(PLAYBOOK.read_text(encoding="utf-8"))[0]
    tasks = []
    for task in play["tasks"]:
        if "ansible.builtin.import_tasks" in task:
            assert task["ansible.builtin.import_tasks"] == "tasks/status-post-github-tokens.yml"
            imported = yaml.safe_load(GITHUB_TOKENS_TASKS.read_text(encoding="utf-8"))
            assert isinstance(imported, list) and all(
                isinstance(entry, dict) for entry in imported)
            tasks.extend(imported)
        else:
            tasks.append(task)
    return tasks


def _report():
    reports = yaml.safe_load(REPORTS.read_text(encoding="utf-8"))["status_post_reports"]
    return next(report for report in reports if report["id"] == "pull-request")


def _fields(task):
    return str({key: value for key, value in task.items() if key not in {"block", "rescue", "always"}})


def _task(name_prefix):
    return next(task for task in _tasks() if task.get("name", "").startswith(name_prefix))


def _render_pr(*, open_total=12, merged_total=3, jobs=5, jobs_status=200, scale):
    report = _report()
    rows = report["metrics"]
    instant = [
        {"status": 200, "json": {"data": {"result": [{"metric": {}, "value": [0, str(open_total)]}]}}},
        {"status": 200, "json": {"data": {"result": [{"metric": {}, "value": [0, str(merged_total)]}]}}},
        {"status": jobs_status, "json": {"data": {"result": [{"metric": {}, "value": [0, str(jobs)]}]}}},
    ]
    return _render(TEMPLATE, {
        "status_post_report": report,
        "status_post_rows": rows,
        "status_post_generated_et": "12:00",
        "status_post_instant_reads": {"results": instant},
        "status_post_previous_reads": {"results": []},
        "status_post_history_reads": {"results": []},
        "status_metric_scale": scale,
    })


def test_the_pr_entry_imports_the_shared_engine_and_report_list():
    wrapper = yaml.safe_load(WRAPPER.read_text(encoding="utf-8"))
    assert wrapper == [{
        "name": "Run the pull-request report through the shared status engine",
        "import_playbook": "status-post.yml",
        "vars": {"status_post": "pull-request"},
    }]
    report = _report()
    assert report["title"] == "Pull-request status"
    assert report["period"] == "24h"
    assert report["mode"] == "daily"
    assert [row["id"] for row in report["metrics"]] == ["open", "merged", "jobs"]
    assert not (ROOT / "playbooks/templates/pr-status-message.j2").exists()


def test_the_run_stays_local_and_unprivileged():
    play = yaml.safe_load(PLAYBOOK.read_text(encoding="utf-8"))[0]
    assert play["hosts"] == "localhost"
    assert play["connection"] == "local"
    assert play["gather_facts"] is False
    assert play["become"] is False
    assert play["vars"]["ansible_become"] is False


def test_the_environment_and_owner_gates_precede_network_requests():
    tasks = _tasks()
    first_uri = next(index for index, task in enumerate(tasks) if "ansible.builtin.uri" in task)
    gate = tasks[0]["ansible.builtin.assert"]["that"]
    assert first_uri > 0
    assert "status_post_name is match('^[a-z0-9-]+$')" in gate
    owners_gate = _task("Require the pull-request census owners")
    assert "PR_CENSUS_OWNERS" in _fields(owners_gate)
    assert tasks.index(owners_gate) < first_uri


def test_github_search_terms_and_metric_labels_come_from_the_report_entry():
    report = _report()
    open_metric, merged_metric, _ = report["metrics"]
    open_search = _task("Search each owner for open pull requests")
    merged_search = _task("Search each owner for pull requests merged")
    for task, query_var in ((open_search, "pr_status_open_terms"),
                            (merged_search, "pr_status_merged_terms")):
        uri = task["ansible.builtin.uri"]
        assert uri["url"] == "{{ pr_status_github_api }}/search/issues?q={{ pr_status_search_terms | urlencode }}"
        assert query_var in _fields(task)
        assert "org:' ~ item" in _fields(task)
        assert "pr_status_excludes | join(' ')" in _fields(task)
        assert uri["headers"]["Authorization"] == "Bearer {{ pr_status_github_tokens[item] }}"
    assert open_metric["terms"] == "is:pr is:open archived:false"
    assert merged_metric["terms"] == "is:pr is:merged"
    sums = _task("Sum the pull-request counts")
    assert "json.total_count" in _fields(sums)
    assert "pr_status_open_searches.results" in _fields(sums)
    assert "pr_status_merged_searches.results" in _fields(sums)


def test_github_tokens_are_masked_and_authenticated_requests_do_not_follow_redirects():
    tasks = _tasks()
    mint = _task("Mint a GitHub read token")
    assert mint["community.hashi_vault.vault_write"]["path"] == "{{ pr_status_github_mint_mount }}/token"
    assert mint["community.hashi_vault.vault_write"]["data"]["permissions"] == {
        "contents": "read", "metadata": "read", "pull_requests": "read"}
    assert mint["failed_when"] is False
    requests = [task["ansible.builtin.uri"] for task in tasks if "ansible.builtin.uri" in task]
    authed = [uri for uri in requests if "Authorization" in uri.get("headers", {})]
    assert len(authed) == 2
    for uri in authed:
        assert uri["follow_redirects"] == "none"
        assert uri["unredirected_headers"] == ["Authorization"]
    for task in tasks:
        if any(marker in _fields(task) for marker in TOKEN_MARKERS):
            assert task.get("no_log") is True, task["name"]


def test_the_jobs_query_is_optional_and_fails_open():
    jobs = _task("Read the configured pull-request jobs query")
    uri = jobs["ansible.builtin.uri"]
    assert "pr_status_jobs_terms" in uri["url"]
    assert jobs["failed_when"] is False
    assert jobs["no_log"] is True
    assert "pr_status_jobs_terms | length > 0" in str(jobs["when"])
    assert _report()["metrics"][2]["query_env"] == "STATUS_JOBS_QUERY"


def test_all_status_posts_use_one_renderer_and_one_publish_task():
    playbook = PLAYBOOK.read_text(encoding="utf-8")
    assert "templates/status-post-message.j2" in playbook
    assert "templates/pr-status-message.j2" not in playbook
    posts = [task for task in _tasks() if task.get("name", "").startswith("Post the status")]
    assert len(posts) == 1
    assert posts[0]["ansible.builtin.uri"]["headers"]["Title"] == "{{ status_post_report.title }}"


def test_the_merged_count_covers_the_last_24_hours():
    since = _task("Read pull-request census inputs")["ansible.builtin.set_fact"]["pr_status_merged_since"]
    assert "- 86400" in since


def test_the_shared_renderer_uses_the_metric_scale_and_metadata_title(metric_scale):
    report = _report()
    text = _render_pr(scale=metric_scale)
    assert text.splitlines() == [
        "12:00",
        f"{expected_mark(metric_scale, report['metrics'][0], 12)} open pull requests: 12",
        f"{no_value_mark(metric_scale, 'informational')} merged in the last 24 h: 3",
        f"{no_value_mark(metric_scale, 'informational')} Hermes cron runs, last hour: 5",
    ]
    assert "Pull-request status" not in text
    assert (report["title"] + text).count(report["title"]) == 1


def test_open_pull_requests_grade_down_from_the_target_of_30(metric_scale):
    row = _report()["metrics"][0]
    def mark(total):
        body = _render_pr(open_total=total, scale=metric_scale)
        return next(line for line in body.splitlines() if "open pull requests:" in line).split(" ", 1)[0]

    assert [mark(total) for total in (30, 31, 40, 41)] == [
        expected_mark(metric_scale, row, total) for total in (30, 31, 40, 41)]


def test_failed_jobs_query_uses_the_shared_unmeasured_mark(metric_scale):
    text = _render_pr(scale=metric_scale, jobs_status=-1)
    assert text.splitlines()[-1] == (
        f"{no_value_mark(metric_scale, 'unmeasured')} Hermes cron runs, last hour: unmeasured")
