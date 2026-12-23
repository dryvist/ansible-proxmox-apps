#!/usr/bin/env node
// Run the GitHub Actions processing step on one response: finished jobs are sent once they end, open jobs on every poll,
// and a pull request that is in both lists once.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

const role = require('./collection_roles.cjs').observabilityRole('cribl_stream');
const template = `${role}/templates/pipelines/github_actions/derive.js.j2`;
const code = fs.readFileSync(template, 'utf8')
  .replace('{{ cribl_stream_github_actions_lookback_seconds }}', '1500')
  .replace('{{ cribl_stream_github_actions_runners_org | to_json }}', '"example"');
const ago = (minutes) => new Date(Date.now() - minutes * 60000).toISOString();

const checkRun = (databaseId, status, startedAt, completedAt) => (
  { databaseId, name: `job ${databaseId}`, status, conclusion: null, startedAt, completedAt });
const suite = {
  createdAt: ago(200),
  status: 'IN_PROGRESS',
  commit: { oid: 'abc' },
  workflowRun: {
    databaseId: 1, runAttempt: 1, event: 'push', createdAt: ago(200), updatedAt: ago(1), workflow: { name: 'CI' },
  },
  checkRuns: { nodes: [
    checkRun(1, 'COMPLETED', ago(30), ago(10)),
    checkRun(2, 'COMPLETED', ago(190), ago(180)),
    checkRun(3, 'IN_PROGRESS', ago(195), null),
    checkRun(4, 'QUEUED', null, null),
  ] },
};
const repository = {
  name: 'demo',
  owner: { login: 'example' },
  pullRequests: { nodes: [{ number: 7, createdAt: ago(300), headRefOid: 'abc', headRefName: 'topic', baseRefName: 'main' }] },
  activePullRequests: { nodes: [{
    headRefOid: 'abc', headRefName: 'topic', baseRefName: 'main',
    commits: { nodes: [{ commit: { checkSuites: { nodes: [suite] } } }] },
  }] },
};

const __e = { github_payload: { data: { repository } } };
vm.runInNewContext(`const __ghaMode = 'events';\n${code}`, { __e });
const jobs = __e.__ghaRows.filter((row) => row.sourcetype === 'github:actions:job').map((row) => row.fields);
assert.deepEqual(Array.from(jobs, (job) => job.job_id), [1, 3, 4]);
assert.equal(jobs[0].duration_seconds, 1200);
assert.equal(jobs[1].duration_seconds, undefined);
assert.deepEqual(Array.from(__e.__ghaRows.filter((row) => row.sourcetype === 'github:pr'), (row) => row.fields.number), [7]);
