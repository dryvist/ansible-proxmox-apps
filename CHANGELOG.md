# Changelog

## [5.183.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.182.0...v5.183.0) (2026-12-28)


### Features

* **ci:** call the shared agent workflows at v4 ([#5025](https://github.com/dryvist/ansible-proxmox-apps/issues/5025)) ([ddb4ac0](https://github.com/dryvist/ansible-proxmox-apps/commit/ddb4ac00981e87ac26b7ec2c47e671c23e464330))
* **playbooks:** mirror add-ons with the key of their bucket ([#5046](https://github.com/dryvist/ansible-proxmox-apps/issues/5046)) ([e23a84b](https://github.com/dryvist/ansible-proxmox-apps/commit/e23a84bd71cd6cc5203542d761f1aceff6aafec3))
* remove the YouTrack settings that moved to the productivity group ([#5027](https://github.com/dryvist/ansible-proxmox-apps/issues/5027)) ([d2c54e2](https://github.com/dryvist/ansible-proxmox-apps/commit/d2c54e26a79335702559632285f1dbd125c75dec))


### Bug Fixes

* **openbao:** keep the merge App's ID from the environment document ([#5034](https://github.com/dryvist/ansible-proxmox-apps/issues/5034)) ([23c49e2](https://github.com/dryvist/ansible-proxmox-apps/commit/23c49e237de2cb3d1729b1256d6e99bdd84ef6b6))
* **servarr:** pin 0.2.1 for the download speed cap ([68cde78](https://github.com/dryvist/ansible-proxmox-apps/commit/68cde78632f311d1bba6f65667dbf88129c78b48))
* **servarr:** pin release 0.2.1 ([#5037](https://github.com/dryvist/ansible-proxmox-apps/issues/5037)) ([68cde78](https://github.com/dryvist/ansible-proxmox-apps/commit/68cde78632f311d1bba6f65667dbf88129c78b48))

## [5.182.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.181.2...v5.182.0) (2026-12-24)


### Features

* **ci:** remove the unused agent jobs ([#5019](https://github.com/dryvist/ansible-proxmox-apps/issues/5019)) ([7a662a4](https://github.com/dryvist/ansible-proxmox-apps/commit/7a662a4e988db7b6b43463352b0afbb2c06d8b30))

## [5.181.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.181.1...v5.181.2) (2026-12-24)


### Bug Fixes

* **wall:** run the map controller steps without privilege escalation ([#5015](https://github.com/dryvist/ansible-proxmox-apps/issues/5015)) ([cafaef3](https://github.com/dryvist/ansible-proxmox-apps/commit/cafaef3864208dda4584e8fbe51023cc1a017054))
* **wall:** run the map's controller steps without privilege escalation ([cafaef3](https://github.com/dryvist/ansible-proxmox-apps/commit/cafaef3864208dda4584e8fbe51023cc1a017054))

## [5.181.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.181.0...v5.181.1) (2026-12-23)


### Bug Fixes

* **status_stack:** require an answer before a check passes ([#5005](https://github.com/dryvist/ansible-proxmox-apps/issues/5005)) ([21159e5](https://github.com/dryvist/ansible-proxmox-apps/commit/21159e5bced977c2531241d7cb822b647bc868cb))

## [5.181.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.180.1...v5.181.0) (2026-12-23)


### Features

* **agent:** qwen-code-local run j-a20f2cf332c4f684 ([4bb2e21](https://github.com/dryvist/ansible-proxmox-apps/commit/4bb2e21cdc053abe0e03c76600eb784cb3e347d2))
* **deps:** pin the secrets collection to v0.228.0 ([#5001](https://github.com/dryvist/ansible-proxmox-apps/issues/5001)) ([050af77](https://github.com/dryvist/ansible-proxmox-apps/commit/050af779ad18a53a7ffc327f7eb95fda8a461f78))
* **status_stack:** probe every package cache with a real request ([#4995](https://github.com/dryvist/ansible-proxmox-apps/issues/4995)) ([736aeea](https://github.com/dryvist/ansible-proxmox-apps/commit/736aeeaf237830c653fec2016fa356ba3d3cf3f8))
* **tests:** run the suite and every template rendering before a push ([#4997](https://github.com/dryvist/ansible-proxmox-apps/issues/4997)) ([a130165](https://github.com/dryvist/ansible-proxmox-apps/commit/a130165bdd04df87eba2cdb9ec46306406aa7ab6))


### Bug Fixes

* **deps:** pin the platform collection at v0.4.0 ([#4999](https://github.com/dryvist/ansible-proxmox-apps/issues/4999)) ([91f4a47](https://github.com/dryvist/ansible-proxmox-apps/commit/91f4a4766eaf40843f399bea4bd9f703aa445e9b))
* **inventory:** probe ssh readiness in dry runs too ([#4993](https://github.com/dryvist/ansible-proxmox-apps/issues/4993)) ([4bb2e21](https://github.com/dryvist/ansible-proxmox-apps/commit/4bb2e21cdc053abe0e03c76600eb784cb3e347d2))


### Performance

* **inventory:** use the shared SSH readiness scan ([#5000](https://github.com/dryvist/ansible-proxmox-apps/issues/5000)) ([594d421](https://github.com/dryvist/ansible-proxmox-apps/commit/594d42173f18d7d437311358350a2b84995d9c8a))

## [5.180.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.180.0...v5.180.1) (2026-12-23)


### Bug Fixes

* **cribl_stream:** keep stored lines valid JSON after the email mask ([#4988](https://github.com/dryvist/ansible-proxmox-apps/issues/4988)) ([c9cdc20](https://github.com/dryvist/ansible-proxmox-apps/commit/c9cdc20b8605e81a98f05bd542856e5cf61ce8f2))

## [5.180.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.179.0...v5.180.0) (2026-12-23)


### Features

* **cribl_stream:** copy the telemetry labels to every step ([#4972](https://github.com/dryvist/ansible-proxmox-apps/issues/4972)) ([268adc2](https://github.com/dryvist/ansible-proxmox-apps/commit/268adc24726ce6225c45f8df528126f84d2ea12e))
* **postgres:** back up both clusters to an encrypted offsite repository ([#4979](https://github.com/dryvist/ansible-proxmox-apps/issues/4979)) ([401cbcd](https://github.com/dryvist/ansible-proxmox-apps/commit/401cbcd1648e2d1cfb364a3e84b59939f51d397c))


### Bug Fixes

* **agent_sandbox:** queue records on disk while the pipeline is away ([#4980](https://github.com/dryvist/ansible-proxmox-apps/issues/4980)) ([5c53a4e](https://github.com/dryvist/ansible-proxmox-apps/commit/5c53a4e2427d0e86c48a62f4033bc5b5bd6d27df))
* **cribl_stream:** cut the router's text in the Langfuse fields too ([#4978](https://github.com/dryvist/ansible-proxmox-apps/issues/4978)) ([8b285dc](https://github.com/dryvist/ansible-proxmox-apps/commit/8b285dc52626e7512155dafe42dc948459886581))
* **cribl_stream:** mask credentials after escape sequences ([#4975](https://github.com/dryvist/ansible-proxmox-apps/issues/4975)) ([7b91b9f](https://github.com/dryvist/ansible-proxmox-apps/commit/7b91b9fa4c98777ab42cbb6c4e8ebdc0bb62b2ea))
* **cribl_stream:** mask every credential format in use ([#4976](https://github.com/dryvist/ansible-proxmox-apps/issues/4976)) ([588f613](https://github.com/dryvist/ansible-proxmox-apps/commit/588f613882a1436927d322b4e818fd5e8adc7be3))
* **cribl_stream:** store the third text vocabulary once in the raw copy ([#4977](https://github.com/dryvist/ansible-proxmox-apps/issues/4977)) ([295e6df](https://github.com/dryvist/ansible-proxmox-apps/commit/295e6dfb38682f972ef46d09dfeb389df0165a30))
* **postgres:** keep the offsite repository off until it is reachable ([#4982](https://github.com/dryvist/ansible-proxmox-apps/issues/4982)) ([96a19b3](https://github.com/dryvist/ansible-proxmox-apps/commit/96a19b37fb7e9499420dd96539ddead0377c1766))
* **upgrade:** update guests that already had a failed unit ([#4981](https://github.com/dryvist/ansible-proxmox-apps/issues/4981)) ([703f6bf](https://github.com/dryvist/ansible-proxmox-apps/commit/703f6bf5be797b77a729f39787bf039e7a191841))

## [5.179.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.178.0...v5.179.0) (2026-12-23)


### Features

* **agent_sandbox:** set the shared telemetry labels on every job ([#4968](https://github.com/dryvist/ansible-proxmox-apps/issues/4968)) ([7c86519](https://github.com/dryvist/ansible-proxmox-apps/commit/7c865194be0b4eed94ab91d5d6770c09de0c378c))
* **cribl_stream:** store the router's text once in the raw archive ([#4970](https://github.com/dryvist/ansible-proxmox-apps/issues/4970)) ([f049f6e](https://github.com/dryvist/ansible-proxmox-apps/commit/f049f6eb99c4bdb70b93c0f0b6853e673107a1bb))
* **grafana_stack:** alert before a Cribl Stream disk reaches its write limit ([#4971](https://github.com/dryvist/ansible-proxmox-apps/issues/4971)) ([92c381f](https://github.com/dryvist/ansible-proxmox-apps/commit/92c381fce9e2c737966617595c7f9e3e7d03cd54))

## [5.178.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.177.0...v5.178.0) (2026-12-23)


### Features

* **cribl_stream:** archive raw traces and sessions to object storage ([#4966](https://github.com/dryvist/ansible-proxmox-apps/issues/4966)) ([2ccf0b3](https://github.com/dryvist/ansible-proxmox-apps/commit/2ccf0b3bbb76c5910abc6bb248bd5e628e40f627))

## [5.177.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.176.0...v5.177.0) (2026-12-23)


### Features

* **postgres:** bundle small files in pgBackRest backups ([#4960](https://github.com/dryvist/ansible-proxmox-apps/issues/4960)) ([d9e2e9e](https://github.com/dryvist/ansible-proxmox-apps/commit/d9e2e9e5a57f6747d0f4950b60f3fccf9cb035aa))


### Bug Fixes

* **cribl_stream:** parse session lines before mapping them to ClickHouse ([#4958](https://github.com/dryvist/ansible-proxmox-apps/issues/4958)) ([6ea0c96](https://github.com/dryvist/ansible-proxmox-apps/commit/6ea0c965f1b7195416d6bdb41156814b5413393b))

## [5.176.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.175.0...v5.176.0) (2026-12-23)


### Features

* **cribl_stream:** cut router question and answer text on the storage trace legs ([#4959](https://github.com/dryvist/ansible-proxmox-apps/issues/4959)) ([bb32bab](https://github.com/dryvist/ansible-proxmox-apps/commit/bb32babe851c9c25a8741028305f875f55c38f60))
* **grafana_stack:** alert when a service behind the proxy fails its requests ([#4955](https://github.com/dryvist/ansible-proxmox-apps/issues/4955)) ([b7dd850](https://github.com/dryvist/ansible-proxmox-apps/commit/b7dd8504e01c05ab2a41b31f0e9e3cf58d2c7d1b))


### Bug Fixes

* **cribl_stream:** repeat a trace delivery to Langfuse that timed out ([#4952](https://github.com/dryvist/ansible-proxmox-apps/issues/4952)) ([6a83c65](https://github.com/dryvist/ansible-proxmox-apps/commit/6a83c655118ea625072df3090c0efe591a3e449b))
* **cribl_stream:** send every span to Splunk and keep whole traces for Phoenix ([#4950](https://github.com/dryvist/ansible-proxmox-apps/issues/4950)) ([e2b04eb](https://github.com/dryvist/ansible-proxmox-apps/commit/e2b04ebc463f0130e05dc71b64bfdddcfc0f243b))
* **cribl_stream:** write metric names with underscores for VictoriaMetrics ([#4956](https://github.com/dryvist/ansible-proxmox-apps/issues/4956)) ([6c2a0ea](https://github.com/dryvist/ansible-proxmox-apps/commit/6c2a0ea36ea8fe4e7d5cd1a26e186563fa0a262a))
* **status-posts:** report LLM load as requests at once of the slots ([#4957](https://github.com/dryvist/ansible-proxmox-apps/issues/4957)) ([d201f29](https://github.com/dryvist/ansible-proxmox-apps/commit/d201f29529e80c8951f51d026f89855cc8def0f8))

## [5.175.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.174.3...v5.175.0) (2026-12-23)


### Features

* **agent_sandbox:** publish the proxy on the default bridge of every sandbox host ([#4867](https://github.com/dryvist/ansible-proxmox-apps/issues/4867)) ([185fa0d](https://github.com/dryvist/ansible-proxmox-apps/commit/185fa0d49f81ffff2fe2b71ef78e54787aa83530))
* **agent_sandbox:** run nix-agent-sandbox 1.39.0 ([#4873](https://github.com/dryvist/ansible-proxmox-apps/issues/4873)) ([9c6bf43](https://github.com/dryvist/ansible-proxmox-apps/commit/9c6bf4377cdceb812eb1ca12256edf0e633e1904))
* **agent_sandbox:** take runner 1.40.1 ([#4931](https://github.com/dryvist/ansible-proxmox-apps/issues/4931)) ([530a049](https://github.com/dryvist/ansible-proxmox-apps/commit/530a0495072628a0aad3f948d0a377c906c12c47))
* **agent-sandbox:** take runner 1.39.1 ([#4911](https://github.com/dryvist/ansible-proxmox-apps/issues/4911)) ([0dc7fd0](https://github.com/dryvist/ansible-proxmox-apps/commit/0dc7fd0db4e717268a3fcb8582766120f3116a0d))
* **agent-sandbox:** take runner 1.40.0 ([#4921](https://github.com/dryvist/ansible-proxmox-apps/issues/4921)) ([43ca3a1](https://github.com/dryvist/ansible-proxmox-apps/commit/43ca3a1c1a41d5f953f77660963eb670fc041441))
* **agent:** qwen-code run j-1931402092146151 ([ed275e7](https://github.com/dryvist/ansible-proxmox-apps/commit/ed275e76802bbaea3d2906c95d474c6a654aea62))
* **agent:** qwen-code-local run j-417b266609c6dfa3 ([43ca3a1](https://github.com/dryvist/ansible-proxmox-apps/commit/43ca3a1c1a41d5f953f77660963eb670fc041441))
* **agent:** qwen-code-qwencloud run j-4aa790938e835546 ([fe0aa65](https://github.com/dryvist/ansible-proxmox-apps/commit/fe0aa65dbf7172a9e7de10573ed112a0fd91570f))
* **agent:** zcode run j-6204dc85248ff6b6 ([30afbc9](https://github.com/dryvist/ansible-proxmox-apps/commit/30afbc99b80c2df6b8c33d904eb3b0ace1574b17))
* **agent:** zcode run j-dbbae71c0e2f436c ([cd9922e](https://github.com/dryvist/ansible-proxmox-apps/commit/cd9922e95271fdb6d2a4c8155fc87041c9b97af9))
* **cribl_stream:** give OpenShell log records their own sourcetype ([#4874](https://github.com/dryvist/ansible-proxmox-apps/issues/4874)) ([a31a60e](https://github.com/dryvist/ansible-proxmox-apps/commit/a31a60e9d7fb5a9a2b8c8ad90395fe3dc514de52))
* **cribl-packs:** mirror packs from the vct-cribl organization ([#4917](https://github.com/dryvist/ansible-proxmox-apps/issues/4917)) ([7280208](https://github.com/dryvist/ansible-proxmox-apps/commit/72802080c9483c9f70ad94fcec31e6e345c9b6f7))
* **deps:** pin the secrets collection to v0.214.0 ([#4864](https://github.com/dryvist/ansible-proxmox-apps/issues/4864)) ([3915bb9](https://github.com/dryvist/ansible-proxmox-apps/commit/3915bb918247a3b712ac29bb063ee06d369dc853))
* **deps:** pin the secrets collection to v0.217.0 ([#4883](https://github.com/dryvist/ansible-proxmox-apps/issues/4883)) ([c531cff](https://github.com/dryvist/ansible-proxmox-apps/commit/c531cffa387d26013fb49197a717dcc01810bff7))
* **deps:** pin the secrets collection to v0.217.1 ([#4887](https://github.com/dryvist/ansible-proxmox-apps/issues/4887)) ([48451e6](https://github.com/dryvist/ansible-proxmox-apps/commit/48451e6171ffb50e4bdc54dd2c64fd4102e42ea3))
* **deps:** pin the secrets collection to v0.218.0 ([#4905](https://github.com/dryvist/ansible-proxmox-apps/issues/4905)) ([061f7ad](https://github.com/dryvist/ansible-proxmox-apps/commit/061f7add5b65a335d2c6f99936a0f990feb75935))
* **deps:** pin the secrets collection to v0.220.3 ([#4933](https://github.com/dryvist/ansible-proxmox-apps/issues/4933)) ([ce799db](https://github.com/dryvist/ansible-proxmox-apps/commit/ce799db52f8963177c0e97494759e0976a204461))
* **deps:** pin the secrets collection to v0.222.0 ([#4938](https://github.com/dryvist/ansible-proxmox-apps/issues/4938)) ([d159061](https://github.com/dryvist/ansible-proxmox-apps/commit/d159061ac78acdef1b042d71f7c54fc51747adb4))
* **deps:** pin the secrets collection to v0.223.0 ([#4945](https://github.com/dryvist/ansible-proxmox-apps/issues/4945)) ([9dc1578](https://github.com/dryvist/ansible-proxmox-apps/commit/9dc1578545304c9ccc93e488b0dc7eda1b9b2741))
* **github_runner_arc:** keep six public review pods waiting ([#4935](https://github.com/dryvist/ansible-proxmox-apps/issues/4935)) ([2f8ddf7](https://github.com/dryvist/ansible-proxmox-apps/commit/2f8ddf7f8d04a221bb05c1ba48a53f83f912a604))
* **github_runner_arc:** keep the work folder of review pods in memory ([#4902](https://github.com/dryvist/ansible-proxmox-apps/issues/4902)) ([3b75a6c](https://github.com/dryvist/ansible-proxmox-apps/commit/3b75a6c3787877f61bf16407f50c0e4c8eaa5321))
* **github_runner_arc:** run a job-start script on every pod ([#4903](https://github.com/dryvist/ansible-proxmox-apps/issues/4903)) ([4bc0ce8](https://github.com/dryvist/ansible-proxmox-apps/commit/4bc0ce8c1a5acaf341420b57ae430e639aef02f2))
* **github_runner_arc:** run the pods on our own runner image ([#4892](https://github.com/dryvist/ansible-proxmox-apps/issues/4892)) ([db2b7b8](https://github.com/dryvist/ansible-proxmox-apps/commit/db2b7b8f26e73e942551e580d6971411353f7435))
* **github_runner_arc:** use the runner image that includes bun ([#4928](https://github.com/dryvist/ansible-proxmox-apps/issues/4928)) ([8282f24](https://github.com/dryvist/ansible-proxmox-apps/commit/8282f2449b1ae608cbffe558ee128c44740b3183))
* **github_runner:** give AI repair jobs their own label on one review slot ([#4847](https://github.com/dryvist/ansible-proxmox-apps/issues/4847)) ([62142d1](https://github.com/dryvist/ansible-proxmox-apps/commit/62142d190f30d291d546a5fb5f01e0908e6c9401))
* **github_runner:** run review jobs on the scale-set pods only ([#4895](https://github.com/dryvist/ansible-proxmox-apps/issues/4895)) ([0efec15](https://github.com/dryvist/ansible-proxmox-apps/commit/0efec15c8966a52bbdb26b93f87680a3a4af4fbb))
* **github_runner:** send runner image pulls and pip through the package caches ([#4900](https://github.com/dryvist/ansible-proxmox-apps/issues/4900)) ([4e4c02d](https://github.com/dryvist/ansible-proxmox-apps/commit/4e4c02d37a1e8d1f3d5156fc589b5f8dcadf1ef7))
* **github_runner:** start the shared job script on the fixed slots ([#4929](https://github.com/dryvist/ansible-proxmox-apps/issues/4929)) ([430f660](https://github.com/dryvist/ansible-proxmox-apps/commit/430f6600ec9f91132667e2704d840bd70a8ede89))
* **grafana:** deploy dashboards v1.63.0 with its new alert rules ([#4858](https://github.com/dryvist/ansible-proxmox-apps/issues/4858)) ([d8fe3f4](https://github.com/dryvist/ansible-proxmox-apps/commit/d8fe3f4b3d31e82cb450a18fb1dd993bcc03f629))
* **grafana:** deploy the Claude session alert with its 30-minute reminder ([#4884](https://github.com/dryvist/ansible-proxmox-apps/issues/4884)) ([3907fee](https://github.com/dryvist/ansible-proxmox-apps/commit/3907fee0d770a9bfdd026ffb6892dcffe1195f44))
* **hatchet_docker:** add a generic Vikunja fan-out ([#4834](https://github.com/dryvist/ansible-proxmox-apps/issues/4834)) ([f4f8aff](https://github.com/dryvist/ansible-proxmox-apps/commit/f4f8aff240b1d525e9fd2604046bb3cb5fd79792))
* **hatchet_docker:** add a generic Vikunja fan-out and schema-bound judgments ([f4f8aff](https://github.com/dryvist/ansible-proxmox-apps/commit/f4f8aff240b1d525e9fd2604046bb3cb5fd79792))
* **hatchet_docker:** rank repairs above improvements in the backlog triage ([#4872](https://github.com/dryvist/ansible-proxmox-apps/issues/4872)) ([b77b237](https://github.com/dryvist/ansible-proxmox-apps/commit/b77b237203d54f7c603d1d84076f81b54a1797e9))
* **hatchet_docker:** run development jobs over REST ([#4878](https://github.com/dryvist/ansible-proxmox-apps/issues/4878)) ([9ee3e9b](https://github.com/dryvist/ansible-proxmox-apps/commit/9ee3e9b55ebfc21f69c7893031ca69d180988488))
* **hatchet_docker:** run the coding loop over REST and feed it from the backlog ([#4877](https://github.com/dryvist/ansible-proxmox-apps/issues/4877)) ([7c8cc5e](https://github.com/dryvist/ansible-proxmox-apps/commit/7c8cc5ec13532215cdc4324af49e2f31c02373e6))
* **hatchet_docker:** sort the backlog by now, next and later ([#4856](https://github.com/dryvist/ansible-proxmox-apps/issues/4856)) ([322b814](https://github.com/dryvist/ansible-proxmox-apps/commit/322b81410a47a9b0298819c6edce4203d26513aa))
* **hatchet_docker:** start a fan-out run by hand and log each answer ([#4862](https://github.com/dryvist/ansible-proxmox-apps/issues/4862)) ([00856db](https://github.com/dryvist/ansible-proxmox-apps/commit/00856dbca51bc1f5f1b652e52775b2845878c5dd))
* **hatchet_docker:** write a triage priority only when two questions agree ([#4890](https://github.com/dryvist/ansible-proxmox-apps/issues/4890)) ([6f2d603](https://github.com/dryvist/ansible-proxmox-apps/commit/6f2d603116a4628744a59716a21adbdda07a0968))
* **inventory:** include the business applications' routes ([#4885](https://github.com/dryvist/ansible-proxmox-apps/issues/4885)) ([0935436](https://github.com/dryvist/ansible-proxmox-apps/commit/0935436eafe2949563f9a31b5643bb34722bacee))
* **nautobot:** load the smart-home job from its own repository ([#4939](https://github.com/dryvist/ansible-proxmox-apps/issues/4939)) ([cb4d2d9](https://github.com/dryvist/ansible-proxmox-apps/commit/cb4d2d96120e4ba0cb1d98fee07a5e3813fc75d9))
* **openshell:** add the OpenShell gateway role ([#4865](https://github.com/dryvist/ansible-proxmox-apps/issues/4865)) ([9adacb4](https://github.com/dryvist/ansible-proxmox-apps/commit/9adacb45d5b3bbfd768e7db84e1e57ad89c22f46))
* **raw_cache:** serve the public Nix binary cache ([#4860](https://github.com/dryvist/ansible-proxmox-apps/issues/4860)) ([ed275e7](https://github.com/dryvist/ansible-proxmox-apps/commit/ed275e76802bbaea3d2906c95d474c6a654aea62))
* read safety sensor availability from Home Assistant ([#4871](https://github.com/dryvist/ansible-proxmox-apps/issues/4871)) ([9f02903](https://github.com/dryvist/ansible-proxmox-apps/commit/9f02903e2ccbf5d1bf317037176f709e47734fe5))
* **verdaccio_cache:** offer npm versions once they are 3 days old ([#4863](https://github.com/dryvist/ansible-proxmox-apps/issues/4863)) ([cd9922e](https://github.com/dryvist/ansible-proxmox-apps/commit/cd9922e95271fdb6d2a4c8155fc87041c9b97af9))
* **vikunja:** declare the coding loop's labels ([#4876](https://github.com/dryvist/ansible-proxmox-apps/issues/4876)) ([fd707aa](https://github.com/dryvist/ansible-proxmox-apps/commit/fd707aa5ce258b01754f4de973b7f10e4928fc58))
* **vikunja:** declare the coding:no label ([#4851](https://github.com/dryvist/ansible-proxmox-apps/issues/4851)) ([73b8aa1](https://github.com/dryvist/ansible-proxmox-apps/commit/73b8aa1c19d8bae8494a8cb1dc7548e8721fe782))
* **vikunja:** give one more agent its own account and board ([#4910](https://github.com/dryvist/ansible-proxmox-apps/issues/4910)) ([b376b6c](https://github.com/dryvist/ansible-proxmox-apps/commit/b376b6c82bca5a7ab0215000e367461d075dacfa))
* **vikunja:** keep a catalog task so agents can see every declared label ([#4838](https://github.com/dryvist/ansible-proxmox-apps/issues/4838)) ([57bc620](https://github.com/dryvist/ansible-proxmox-apps/commit/57bc620fb7d32269e0616fb52cf9b3facc07082a))
* **vikunja:** notify the agent gateway when an Inbox task gets an assignee ([#4853](https://github.com/dryvist/ansible-proxmox-apps/issues/4853)) ([d1d3e57](https://github.com/dryvist/ansible-proxmox-apps/commit/d1d3e5773c59fb4aec468adb81984353a2a36ff5))
* **wall:** serve the repository dependency graph ([#4942](https://github.com/dryvist/ansible-proxmox-apps/issues/4942)) ([7a6205b](https://github.com/dryvist/ansible-proxmox-apps/commit/7a6205bd8910e53aa1ca498083ea10262de846ee))
* **work_loop:** make judgments schema-bound ([#4837](https://github.com/dryvist/ansible-proxmox-apps/issues/4837)) ([93f4e33](https://github.com/dryvist/ansible-proxmox-apps/commit/93f4e33218eee5cc149589eb772574432b883355))
* **workstation:** recover the workstation when it starts no new programs ([#4859](https://github.com/dryvist/ansible-proxmox-apps/issues/4859)) ([ddf8190](https://github.com/dryvist/ansible-proxmox-apps/commit/ddf819022769ee3d1e926ba8627a7fd45b6972e2))
* **youtrack:** declare the clerk project team memberships ([#4901](https://github.com/dryvist/ansible-proxmox-apps/issues/4901)) ([2dcaa82](https://github.com/dryvist/ansible-proxmox-apps/commit/2dcaa82b81757544da2b7c036a6524a6b7206cfb))
* **zammad:** switch on the built-in MCP server ([#4855](https://github.com/dryvist/ansible-proxmox-apps/issues/4855)) ([15c6318](https://github.com/dryvist/ansible-proxmox-apps/commit/15c6318b594c78331c33e4fcc070cd6aea57e2e1))
* **zot:** serve the image cache read-only ([#4848](https://github.com/dryvist/ansible-proxmox-apps/issues/4848)) ([5c00e7c](https://github.com/dryvist/ansible-proxmox-apps/commit/5c00e7c3fa34940a5dace2079f92bf4d6b434739))


### Bug Fixes

* **agent_sandbox:** use the current GitHub login in the dispatch owner list ([#4880](https://github.com/dryvist/ansible-proxmox-apps/issues/4880)) ([0a8bc36](https://github.com/dryvist/ansible-proxmox-apps/commit/0a8bc361f37778f6feef51d23b543138963fd70c))
* **apt:** keep version-limited packages on their declared version ([#4923](https://github.com/dryvist/ansible-proxmox-apps/issues/4923)) ([9ca3ad1](https://github.com/dryvist/ansible-proxmox-apps/commit/9ca3ad174c08cbdaee6d4491248ed7c7f37c2d7b))
* check configurations with their own program before they go live ([#4930](https://github.com/dryvist/ansible-proxmox-apps/issues/4930)) ([a6261c3](https://github.com/dryvist/ansible-proxmox-apps/commit/a6261c3d38d39440d53c0d8badc8898220a7ce05))
* **cribl_stream:** keep a Grafana alert message whole ([#4913](https://github.com/dryvist/ansible-proxmox-apps/issues/4913)) ([a9585cf](https://github.com/dryvist/ansible-proxmox-apps/commit/a9585cfad9a118765f184e7db285319ea5932c08))
* **cribl_stream:** let traces wait for Langfuse instead of dropping them ([#4946](https://github.com/dryvist/ansible-proxmox-apps/issues/4946)) ([50d1e14](https://github.com/dryvist/ansible-proxmox-apps/commit/50d1e14eaf8a8848720e692b6e452f4c3d0796f2))
* **cribl_stream:** list the repositories for GitHub Actions job times ([#4916](https://github.com/dryvist/ansible-proxmox-apps/issues/4916)) ([ab59406](https://github.com/dryvist/ansible-proxmox-apps/commit/ab5940693cfb429b743cea67500fd31bd46e1acb))
* **cribl_stream:** read GitHub Actions job times with a valid query ([#4889](https://github.com/dryvist/ansible-proxmox-apps/issues/4889)) ([a9742f8](https://github.com/dryvist/ansible-proxmox-apps/commit/a9742f8da33769d1324efad270ab4d50e6a641b0))
* **cribl_stream:** send GitHub job run times for every repository ([#4941](https://github.com/dryvist/ansible-proxmox-apps/issues/4941)) ([d832849](https://github.com/dryvist/ansible-proxmox-apps/commit/d8328493b0f7c16b3988ddc75c618a4a26b1b11c))
* **cribl_stream:** send Stream's own metrics to VictoriaMetrics ([#4947](https://github.com/dryvist/ansible-proxmox-apps/issues/4947)) ([0dc5dc7](https://github.com/dryvist/ansible-proxmox-apps/commit/0dc5dc77d4e5620e7b9c4d1922fbee2a6f10869d))
* fetch the antigravity pack from its current repository ([#4893](https://github.com/dryvist/ansible-proxmox-apps/issues/4893)) ([ea0089e](https://github.com/dryvist/ansible-proxmox-apps/commit/ea0089e36229e1e318c46c72ab93d5c82b4497de))
* **git_mirror:** use the current GitHub login for the personal installation ([#4881](https://github.com/dryvist/ansible-proxmox-apps/issues/4881)) ([88285bc](https://github.com/dryvist/ansible-proxmox-apps/commit/88285bc58738b3bf7c36a5875c2b231b6506d9bc))
* **github_runner_arc:** hand the apt cache to pod runner jobs ([9b92cfc](https://github.com/dryvist/ansible-proxmox-apps/commit/9b92cfca2379979302551a2a8bc3e1f905ecc196))
* **github_runner_arc:** pass the package proxy to scale-set jobs ([#4852](https://github.com/dryvist/ansible-proxmox-apps/issues/4852)) ([9b92cfc](https://github.com/dryvist/ansible-proxmox-apps/commit/9b92cfca2379979302551a2a8bc3e1f905ecc196))
* **github_runner_arc:** pin the runner image and set OPENBAO_ADDR ([#4879](https://github.com/dryvist/ansible-proxmox-apps/issues/4879)) ([58e2f6c](https://github.com/dryvist/ansible-proxmox-apps/commit/58e2f6ca7d0d6e06923a602bcd64e4d72bd176d4))
* **github_runner:** end a stopped runner slot as inactive ([#4932](https://github.com/dryvist/ansible-proxmox-apps/issues/4932)) ([8c29a89](https://github.com/dryvist/ansible-proxmox-apps/commit/8c29a89f71bb08f590f4d789d55b29b8efac19c2))
* **github_runner:** restart only pool slots with a changed environment file ([#4868](https://github.com/dryvist/ansible-proxmox-apps/issues/4868)) ([f7b5d90](https://github.com/dryvist/ansible-proxmox-apps/commit/f7b5d90314056312c68cf829793e633c474777ef))
* **github_runner:** use every slot of the first CI host for reviews ([#4846](https://github.com/dryvist/ansible-proxmox-apps/issues/4846)) ([c4404a8](https://github.com/dryvist/ansible-proxmox-apps/commit/c4404a80ef31a5dc682ea7aec27d0e47c1c7fa52))
* **grafana_stack:** alert on missing drive health data only for real drives ([#4897](https://github.com/dryvist/ansible-proxmox-apps/issues/4897)) ([b01b6dc](https://github.com/dryvist/ansible-proxmox-apps/commit/b01b6dcb728221c64b101efc6f417a4a6cc9610f))
* **grafana_stack:** deploy dashboards v1.64.2 ([#4899](https://github.com/dryvist/ansible-proxmox-apps/issues/4899)) ([cb5a78d](https://github.com/dryvist/ansible-proxmox-apps/commit/cb5a78d09aa3aaa846912c51e04e452dbfdf53d9))
* **grafana_stack:** deploy dashboards v1.64.3 ([#4915](https://github.com/dryvist/ansible-proxmox-apps/issues/4915)) ([84f403f](https://github.com/dryvist/ansible-proxmox-apps/commit/84f403f0f5ef1b3e60cbf1f02e7e8837fd4d3fd3))
* **grafana_stack:** install the backup age and ZFS quota alert rules ([#4894](https://github.com/dryvist/ansible-proxmox-apps/issues/4894)) ([6177560](https://github.com/dryvist/ansible-proxmox-apps/commit/6177560b164387ebce59e6d7b4540c1f52c37a20))
* **grafana_stack:** install the trace destination alert rules ([#4949](https://github.com/dryvist/ansible-proxmox-apps/issues/4949)) ([78b9124](https://github.com/dryvist/ansible-proxmox-apps/commit/78b91243b3fff0a92859fb5cc53aaf7a2af40072))
* **hatchet_docker:** give a coding task back when its run sends no result ([#4919](https://github.com/dryvist/ansible-proxmox-apps/issues/4919)) ([b193526](https://github.com/dryvist/ansible-proxmox-apps/commit/b19352632d026a6bcc3de6ac0aa501ebdf773d29))
* **hatchet_docker:** rank repository splits above tidying in the triage ([#4888](https://github.com/dryvist/ansible-proxmox-apps/issues/4888)) ([391bc1f](https://github.com/dryvist/ansible-proxmox-apps/commit/391bc1f1e8b9653f5de33b4968e07a4f69b36ff5))
* **hatchet:** look up ready tasks by the openhands:ready label only ([#4842](https://github.com/dryvist/ansible-proxmox-apps/issues/4842)) ([6512b17](https://github.com/dryvist/ansible-proxmox-apps/commit/6512b17594f0d39d18622302d25627de50e3c832))
* **immich:** size the server by its guest and check files weekly ([#4926](https://github.com/dryvist/ansible-proxmox-apps/issues/4926)) ([49a36e3](https://github.com/dryvist/ansible-proxmox-apps/commit/49a36e3db30360f20ede40c96fea6fbab5cd4914))
* **nautobot:** read the drift event token from the secret store ([#4936](https://github.com/dryvist/ansible-proxmox-apps/issues/4936)) ([ff33c97](https://github.com/dryvist/ansible-proxmox-apps/commit/ff33c97d19b6c342e77f27d9ddf814d70713c79a))
* **object_storage:** keep every Langfuse trace ([#4943](https://github.com/dryvist/ansible-proxmox-apps/issues/4943)) ([963546e](https://github.com/dryvist/ansible-proxmox-apps/commit/963546e05d3e0032bbfc2173127a14b919c88485))
* **openhands:** start a task run on its dispatch comment ([#4857](https://github.com/dryvist/ansible-proxmox-apps/issues/4857)) ([d5a8a89](https://github.com/dryvist/ansible-proxmox-apps/commit/d5a8a89100d10cd165e999df868c4126f222ec06))
* **openhands:** start one run for each dispatch of a task ([#4918](https://github.com/dryvist/ansible-proxmox-apps/issues/4918)) ([6b96baf](https://github.com/dryvist/ansible-proxmox-apps/commit/6b96baf5c46d750c06e690882ec1854b03f7ec8c))
* **postgres:** accept null optional fields on database consumers ([#4850](https://github.com/dryvist/ansible-proxmox-apps/issues/4850)) ([0127e49](https://github.com/dryvist/ansible-proxmox-apps/commit/0127e49c10956edbcbdbd40e4d5ca361db86b89f))
* **postgres:** create the pgBackRest stanza only where a repo lacks it ([#4906](https://github.com/dryvist/ansible-proxmox-apps/issues/4906)) ([672d196](https://github.com/dryvist/ansible-proxmox-apps/commit/672d196eb19aa706aaef0af53460de733abb8f89))
* **postgres:** give pgBackRest ten minutes for one answer of the object store ([#4891](https://github.com/dryvist/ansible-proxmox-apps/issues/4891)) ([fe9b36b](https://github.com/dryvist/ansible-proxmox-apps/commit/fe9b36b363f43822f26f688d062d5cf8681ba013))
* **postgres:** set no_log on every task that carries a password ([#4907](https://github.com/dryvist/ansible-proxmox-apps/issues/4907)) ([fc105f5](https://github.com/dryvist/ansible-proxmox-apps/commit/fc105f5113bf8840e30a33b2d542972c88ed54f9))
* **prometheus:** deploy the running-requests recording rules ([#4839](https://github.com/dryvist/ansible-proxmox-apps/issues/4839)) ([30afbc9](https://github.com/dryvist/ansible-proxmox-apps/commit/30afbc99b80c2df6b8c33d904eb3b0ace1574b17))
* **prometheus:** scrape the secondary GPU engine once per served model ([#4922](https://github.com/dryvist/ansible-proxmox-apps/issues/4922)) ([f4102c5](https://github.com/dryvist/ansible-proxmox-apps/commit/f4102c5ff0b38d947f3c845bc53e9bab8a519b04))
* **raw_cache:** keep the installed nginx stable version ([#4882](https://github.com/dryvist/ansible-proxmox-apps/issues/4882)) ([96ddb91](https://github.com/dryvist/ansible-proxmox-apps/commit/96ddb913788bfda071fdb54c4aa8955922f45231))
* report running requests per machine in the gpu status post ([56703a4](https://github.com/dryvist/ansible-proxmox-apps/commit/56703a4062786b30827fc5edbbb903f51ef3596c))
* **service_deadman:** install curl for the validator ([#4925](https://github.com/dryvist/ansible-proxmox-apps/issues/4925)) ([f4933a6](https://github.com/dryvist/ansible-proxmox-apps/commit/f4933a6674878d2c51294899ee133204897693ca))
* start timers after a slow boot as well ([#4927](https://github.com/dryvist/ansible-proxmox-apps/issues/4927)) ([226d824](https://github.com/dryvist/ansible-proxmox-apps/commit/226d824f7c334922d29e0a8eb7bbab4da8a9ec1a))
* **status_stack:** ask Grafana itself for its health ([#4898](https://github.com/dryvist/ansible-proxmox-apps/issues/4898)) ([539c373](https://github.com/dryvist/ansible-proxmox-apps/commit/539c373af97d4daa022591bbd79ecfb374c03173))
* **status-post:** report running requests per machine in the GPU post ([#4870](https://github.com/dryvist/ansible-proxmox-apps/issues/4870)) ([56703a4](https://github.com/dryvist/ansible-proxmox-apps/commit/56703a4062786b30827fc5edbbb903f51ef3596c))
* **status:** correct three checks that don't match their service ([#4924](https://github.com/dryvist/ansible-proxmox-apps/issues/4924)) ([8b049a5](https://github.com/dryvist/ansible-proxmox-apps/commit/8b049a59e5ec2abef1f5d9dee8e85fca94368aaa))
* **traefik:** check open HTTP/2 backend connections ([#4934](https://github.com/dryvist/ansible-proxmox-apps/issues/4934)) ([e11b487](https://github.com/dryvist/ansible-proxmox-apps/commit/e11b487f13db8b0f31a21fac6ecfcbedcd3dc5b0))
* **upgrade:** split the nights, isolate failures and snapshot first ([#4937](https://github.com/dryvist/ansible-proxmox-apps/issues/4937)) ([cef524a](https://github.com/dryvist/ansible-proxmox-apps/commit/cef524a88f81b0fa109173f96b3445a715f8194d))
* **upgrade:** stop a FUSE container while its snapshot is taken ([#4951](https://github.com/dryvist/ansible-proxmox-apps/issues/4951)) ([fe0aa65](https://github.com/dryvist/ansible-proxmox-apps/commit/fe0aa65dbf7172a9e7de10573ed112a0fd91570f))
* **vikunja:** let the workstation agents write on the Hermes board ([#4944](https://github.com/dryvist/ansible-proxmox-apps/issues/4944)) ([eb7a6da](https://github.com/dryvist/ansible-proxmox-apps/commit/eb7a6da41722043ee865b2576b504fdfb26cf924))
* **vikunja:** send the target address with a webhook update ([#4896](https://github.com/dryvist/ansible-proxmox-apps/issues/4896)) ([f118d74](https://github.com/dryvist/ansible-proxmox-apps/commit/f118d7458ea1faddd0c8bdcc00f4a1dca44244a5))
* **zot:** restart before the health and access checks ([#4854](https://github.com/dryvist/ansible-proxmox-apps/issues/4854)) ([9269f40](https://github.com/dryvist/ansible-proxmox-apps/commit/9269f406b8fc12588c0d1df2d51e924251a6d6bc))

## [5.174.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.174.2...v5.174.3) (2026-12-22)


### Bug Fixes

* **agent_sandbox:** run nix-agent-sandbox 1.37.1 ([#4840](https://github.com/dryvist/ansible-proxmox-apps/issues/4840)) ([e96d1ab](https://github.com/dryvist/ansible-proxmox-apps/commit/e96d1abf9fa5f41a262b76a2380d1d09e35916ec))

## [5.174.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.174.1...v5.174.2) (2026-12-22)


### Bug Fixes

* **deps:** use collection-apps v0.1.3 ([#4830](https://github.com/dryvist/ansible-proxmox-apps/issues/4830)) ([5bb0b05](https://github.com/dryvist/ansible-proxmox-apps/commit/5bb0b05eabfe12500f9b5729898662015afe06a3))

## [5.174.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.174.0...v5.174.1) (2026-12-21)


### Bug Fixes

* **deps:** pin secrets management collection v0.210.1 ([#4827](https://github.com/dryvist/ansible-proxmox-apps/issues/4827)) ([e01d5a9](https://github.com/dryvist/ansible-proxmox-apps/commit/e01d5a9eb4c0526f3e37982e13b4d7d04bc58081))

## [5.174.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.173.1...v5.174.0) (2026-12-21)


### Features

* **playbooks:** consume eleven released collection roles ([#4824](https://github.com/dryvist/ansible-proxmox-apps/issues/4824)) ([0ea1a92](https://github.com/dryvist/ansible-proxmox-apps/commit/0ea1a9284e65081c2ee411a27bb45aaa938a7f29))

## [5.173.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.173.0...v5.173.1) (2026-12-21)


### Bug Fixes

* **vikunja:** reconcile tracker labels as their owner ([#4818](https://github.com/dryvist/ansible-proxmox-apps/issues/4818)) ([bc02582](https://github.com/dryvist/ansible-proxmox-apps/commit/bc0258215e112a1538bb1c10f2aa41638ec0b210))

## [5.173.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.172.0...v5.173.0) (2026-12-21)


### Features

* **nautobot:** add smart home source sync ([#4817](https://github.com/dryvist/ansible-proxmox-apps/issues/4817)) ([59afb7e](https://github.com/dryvist/ansible-proxmox-apps/commit/59afb7e9b3b1ad38f4bb751308bdfb1622acb407))


### Bug Fixes

* **deps:** pin the nautobot collection to its release ([#4816](https://github.com/dryvist/ansible-proxmox-apps/issues/4816)) ([c0271d9](https://github.com/dryvist/ansible-proxmox-apps/commit/c0271d9d88fa139d0f5520a2954ff885286f175e))

## [5.172.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.171.3...v5.172.0) (2026-12-21)


### Features

* **nautobot:** add the Home Assistant fetch helper ([#4811](https://github.com/dryvist/ansible-proxmox-apps/issues/4811)) ([9c5c427](https://github.com/dryvist/ansible-proxmox-apps/commit/9c5c427d68bc678daccbff21ecca4b0d21e59bd2))

## [5.171.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.171.2...v5.171.3) (2026-12-21)


### Bug Fixes

* **vikunja:** grant agent identities task list and create routes ([#4781](https://github.com/dryvist/ansible-proxmox-apps/issues/4781)) ([208b03a](https://github.com/dryvist/ansible-proxmox-apps/commit/208b03ac3285b01f91147d2444635ca9876b1426))

## [5.171.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.171.1...v5.171.2) (2026-12-21)


### Bug Fixes

* **deps:** pin secrets management collection release ([#4793](https://github.com/dryvist/ansible-proxmox-apps/issues/4793)) ([84e1bc8](https://github.com/dryvist/ansible-proxmox-apps/commit/84e1bc83916268eb42ec255853e055579a3ba779))

## [5.171.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.171.0...v5.171.1) (2026-12-21)


### Bug Fixes

* **hatchet_docker:** call Pepper's clerk alias from the work loop ([#4800](https://github.com/dryvist/ansible-proxmox-apps/issues/4800)) ([606f6d7](https://github.com/dryvist/ansible-proxmox-apps/commit/606f6d7c90c5f23bf4bb154544a59e27d8810666))
* **vikunja:** use colons in pipeline labels ([#4790](https://github.com/dryvist/ansible-proxmox-apps/issues/4790)) ([a91da34](https://github.com/dryvist/ansible-proxmox-apps/commit/a91da34a447fa329d2f02450053daa503b73603d))

## [5.171.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.170.1...v5.171.0) (2026-12-21)


### Features

* **dashboard_catalog:** Hermes Webapp health checks and Cloud tile ([#4774](https://github.com/dryvist/ansible-proxmox-apps/issues/4774)) ([ad7dda4](https://github.com/dryvist/ansible-proxmox-apps/commit/ad7dda4c825587626b0a3b68aa61001be2406061))

## [5.170.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.170.0...v5.170.1) (2026-12-21)


### Bug Fixes

* **hatchet_docker:** use the per-agent clerk model name in the work loop ([#4801](https://github.com/dryvist/ansible-proxmox-apps/issues/4801)) ([6fda4be](https://github.com/dryvist/ansible-proxmox-apps/commit/6fda4be22f5478d4e94eb658fce39c0141ee73c2))

## [5.170.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.169.0...v5.170.0) (2026-12-20)


### Features

* **hatchet-docker:** unpause work-loop dispatch ([#4797](https://github.com/dryvist/ansible-proxmox-apps/issues/4797)) ([360e159](https://github.com/dryvist/ansible-proxmox-apps/commit/360e1594f85d50e82bb35d5549d5465aacedd45e))

## [5.169.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.168.1...v5.169.0) (2026-12-20)


### Features

* **work-loop:** add attempt-aware dispatch reconciliation ([#4787](https://github.com/dryvist/ansible-proxmox-apps/issues/4787)) ([e17c184](https://github.com/dryvist/ansible-proxmox-apps/commit/e17c184b4ae853eb47362c151dffa31ec404aa8b))

## [5.168.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.168.0...v5.168.1) (2026-12-20)


### Bug Fixes

* **molecule:** poll elected patroni leader once ([#4783](https://github.com/dryvist/ansible-proxmox-apps/issues/4783)) ([dd38d76](https://github.com/dryvist/ansible-proxmox-apps/commit/dd38d761085e7b1edb9b24ba6b2271cd676f625b))

## [5.168.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.167.0...v5.168.0) (2026-12-20)


### Features

* **agent_sandbox:** run nix-agent-sandbox 1.37.0 ([#4782](https://github.com/dryvist/ansible-proxmox-apps/issues/4782)) ([1a4b987](https://github.com/dryvist/ansible-proxmox-apps/commit/1a4b987f5099ee25423198592551274dd0aa878d))

## [5.167.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.166.0...v5.167.0) (2026-12-20)


### Features

* **prometheus_stack:** read ZCode quota through the router pass-through ([#4777](https://github.com/dryvist/ansible-proxmox-apps/issues/4777)) ([2a87c45](https://github.com/dryvist/ansible-proxmox-apps/commit/2a87c458fc8772b9a763e8410e679fd4d58f59dc))

## [5.166.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.165.4...v5.166.0) (2026-12-20)


### Features

* **agent_sandbox:** run nix-agent-sandbox 1.36.0 with ZCode jobs ([#4775](https://github.com/dryvist/ansible-proxmox-apps/issues/4775)) ([a176612](https://github.com/dryvist/ansible-proxmox-apps/commit/a176612858b83b84d2a5d4355217ddfda470d0b6))

## [5.165.4](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.165.3...v5.165.4) (2026-12-20)


### Bug Fixes

* **authelia:** read the household user through the shared secrets role ([#4769](https://github.com/dryvist/ansible-proxmox-apps/issues/4769)) ([bc12b44](https://github.com/dryvist/ansible-proxmox-apps/commit/bc12b448f521e5ae29cf42580a0a1d27d366e5ee))

## [5.165.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.165.2...v5.165.3) (2026-12-20)


### Bug Fixes

* **apt_cacher_ng:** pass through the Adoptium apt repository ([#4768](https://github.com/dryvist/ansible-proxmox-apps/issues/4768)) ([132cb3a](https://github.com/dryvist/ansible-proxmox-apps/commit/132cb3a5fbac1c0873918c5c7a4ac2161696f2f7))

## [5.165.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.165.1...v5.165.2) (2026-12-20)


### Bug Fixes

* **cribl_stream:** read the agent-evals HEC token with a valid secret kind ([#4764](https://github.com/dryvist/ansible-proxmox-apps/issues/4764)) ([2f0ad82](https://github.com/dryvist/ansible-proxmox-apps/commit/2f0ad82199ca92c83ea133748a6da3a5140f98c8))

## [5.165.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.165.0...v5.165.1) (2026-12-20)


### Bug Fixes

* **technitium_install:** deploy pinned builds atomically ([#4744](https://github.com/dryvist/ansible-proxmox-apps/issues/4744)) ([fdb6dbc](https://github.com/dryvist/ansible-proxmox-apps/commit/fdb6dbc850ed80e29ab225fa91422bee7619912b))

## [5.165.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.164.0...v5.165.0) (2026-12-20)


### Features

* **cribl_stream:** accept the agent-evals HEC token ([#4758](https://github.com/dryvist/ansible-proxmox-apps/issues/4758)) ([62b7127](https://github.com/dryvist/ansible-proxmox-apps/commit/62b7127261d24c82a53d24281d7fe4ae736755ca))

## [5.164.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.163.0...v5.164.0) (2026-12-20)


### Features

* **authelia:** read the optional household SSO user from OpenBao ([#4754](https://github.com/dryvist/ansible-proxmox-apps/issues/4754)) ([32a8109](https://github.com/dryvist/ansible-proxmox-apps/commit/32a810966bde5f81ec615c1e80f3ff88560c76e5))

## [5.163.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.162.0...v5.163.0) (2026-12-20)


### Features

* **ntfy:** add optional YouTrack eval route ([#4747](https://github.com/dryvist/ansible-proxmox-apps/issues/4747)) ([954d2cc](https://github.com/dryvist/ansible-proxmox-apps/commit/954d2cc65b68878d5b68702538b3de33eef4d43d))

## [5.162.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.161.0...v5.162.0) (2026-12-20)


### Features

* **log-policy:** apply bounded logging to managed Linux guests ([#4746](https://github.com/dryvist/ansible-proxmox-apps/issues/4746)) ([2497510](https://github.com/dryvist/ansible-proxmox-apps/commit/2497510de7d6206d8a7d32172a17d70ec5150936))

## [5.161.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.160.1...v5.161.0) (2026-12-20)


### Features

* **agent_sandbox:** raise the job backstop to four hours ([#4741](https://github.com/dryvist/ansible-proxmox-apps/issues/4741)) ([a27b9b7](https://github.com/dryvist/ansible-proxmox-apps/commit/a27b9b7e3cf47538690d2c336ad42d02e182b10c))

## [5.160.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.160.0...v5.160.1) (2026-12-20)


### Bug Fixes

* **cribl_stream:** keep Claude delegation and history events on the Splunk leg ([#4738](https://github.com/dryvist/ansible-proxmox-apps/issues/4738)) ([ea833b0](https://github.com/dryvist/ansible-proxmox-apps/commit/ea833b0449d76b66c345fe4f6cf15a5ee15f5081))

## [5.160.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.159.0...v5.160.0) (2026-12-20)


### Features

* **agent_sandbox:** run nix-agent-sandbox 1.35.0 ([#4735](https://github.com/dryvist/ansible-proxmox-apps/issues/4735)) ([77f8c39](https://github.com/dryvist/ansible-proxmox-apps/commit/77f8c393e7e94917edc3c4ecd0a39a6ec11c6d93))

## [5.159.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.158.1...v5.159.0) (2026-12-20)


### Features

* **grafana_stack:** alert on failing, stale or missing disk SMART data ([#4721](https://github.com/dryvist/ansible-proxmox-apps/issues/4721)) ([1a719a7](https://github.com/dryvist/ansible-proxmox-apps/commit/1a719a7deff538244295b12ae5603723c7e2f16a))

## [5.158.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.158.0...v5.158.1) (2026-12-20)


### Bug Fixes

* **grafana_stack:** pin dashboards v1.60.1 ([#4726](https://github.com/dryvist/ansible-proxmox-apps/issues/4726)) ([5583b69](https://github.com/dryvist/ansible-proxmox-apps/commit/5583b69def8583732eb7674c9411335d29452242))

## [5.158.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.157.4...v5.158.0) (2026-12-20)


### Features

* **youtrack:** pin ansible-youtrack v0.13.0 for the two-line closure posts ([#4722](https://github.com/dryvist/ansible-proxmox-apps/issues/4722)) ([c264a35](https://github.com/dryvist/ansible-proxmox-apps/commit/c264a357dd1cdd657c2305ff2b901983d27b2d74))

## [5.157.4](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.157.3...v5.157.4) (2026-12-19)


### Bug Fixes

* **youtrack:** pin ansible-youtrack v0.12.2 for the closure-log fix ([#4718](https://github.com/dryvist/ansible-proxmox-apps/issues/4718)) ([f42cd30](https://github.com/dryvist/ansible-proxmox-apps/commit/f42cd307b4b42933b8f10223f358562af01e4a48))

## [5.157.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.157.2...v5.157.3) (2026-12-19)


### Bug Fixes

* **youtrack:** assign agent accounts Agent Writer instead of Contributor ([#4715](https://github.com/dryvist/ansible-proxmox-apps/issues/4715)) ([40d4a1e](https://github.com/dryvist/ansible-proxmox-apps/commit/40d4a1e7ce4425d431f7e5a04ed8531f4a3962e0))

## [5.157.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.157.1...v5.157.2) (2026-12-19)


### Bug Fixes

* **nautobot:** read the sync-in tokens from grammar leaves through the resolver ([#4712](https://github.com/dryvist/ansible-proxmox-apps/issues/4712)) ([63ea85f](https://github.com/dryvist/ansible-proxmox-apps/commit/63ea85f0daa88fdc203f9741af4049f619fe1857))

## [5.157.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.157.0...v5.157.1) (2026-12-19)


### Bug Fixes

* **youtrack:** run hub_roles with the YouTrack-scoped token on collection v0.12.1 ([#4709](https://github.com/dryvist/ansible-proxmox-apps/issues/4709)) ([196f760](https://github.com/dryvist/ansible-proxmox-apps/commit/196f7606593f7fbfcb8e71e0265b793d66c5886b))

## [5.157.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.156.0...v5.157.0) (2026-12-19)


### Features

* **status-post:** fold the pull-request report into the shared status path ([#4704](https://github.com/dryvist/ansible-proxmox-apps/issues/4704)) ([9cd11b2](https://github.com/dryvist/ansible-proxmox-apps/commit/9cd11b24541ad413b60457e84049dd783c774cad))

## [5.156.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.155.5...v5.156.0) (2026-12-19)


### Features

* **status-post:** post hourly reports on change with one daily GPU summary ([#4703](https://github.com/dryvist/ansible-proxmox-apps/issues/4703)) ([30f81a3](https://github.com/dryvist/ansible-proxmox-apps/commit/30f81a30e1b0125543712ab0f87dde74c2cf2c80))

## [5.155.5](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.155.4...v5.155.5) (2026-12-19)


### Bug Fixes

* **youtrack:** pin the jpe_ansible.youtrack collection to v0.12.0 ([#4699](https://github.com/dryvist/ansible-proxmox-apps/issues/4699)) ([d1badfc](https://github.com/dryvist/ansible-proxmox-apps/commit/d1badfc0528864d3cbf8b276589140225057fba2))

## [5.155.4](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.155.3...v5.155.4) (2026-12-19)


### Bug Fixes

* **youtrack:** assign agent accounts Contributor while Agent Writer lacks YouTrack permissions ([#4696](https://github.com/dryvist/ansible-proxmox-apps/issues/4696)) ([7c39fb1](https://github.com/dryvist/ansible-proxmox-apps/commit/7c39fb1053ed6a9667cce93f70eb03d0ee058f45))

## [5.155.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.155.2...v5.155.3) (2026-12-19)


### Bug Fixes

* **youtrack:** leave attachment and article create permissions out of Agent Writer ([#4690](https://github.com/dryvist/ansible-proxmox-apps/issues/4690)) ([fb847c3](https://github.com/dryvist/ansible-proxmox-apps/commit/fb847c34a3ad51ed416f3ed0edf817e5ac67cc69))
* **youtrack:** manage the shared agent write account as an exclusive Agent Writer ([#4693](https://github.com/dryvist/ansible-proxmox-apps/issues/4693)) ([d825d73](https://github.com/dryvist/ansible-proxmox-apps/commit/d825d73269170e3920c99de1a8a036e068afff99))

## [5.155.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.155.1...v5.155.2) (2026-12-19)


### Bug Fixes

* **postgres:** fetch consumer passwords as the semaphore identity ([#4689](https://github.com/dryvist/ansible-proxmox-apps/issues/4689)) ([c1d89a1](https://github.com/dryvist/ansible-proxmox-apps/commit/c1d89a1c23b292cb4437611aecdeb6bc35abf0ef))

## [5.155.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.155.0...v5.155.1) (2026-12-19)


### Bug Fixes

* **grafana_stack:** count Claude Code launch events and sum them per window ([#4679](https://github.com/dryvist/ansible-proxmox-apps/issues/4679)) ([fc1b48e](https://github.com/dryvist/ansible-proxmox-apps/commit/fc1b48eab33e00306846f5f03a183738b42c8ee5))

## [5.155.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.154.3...v5.155.0) (2026-12-19)


### Features

* **youtrack:** give agent accounts a role without delete permissions ([#4683](https://github.com/dryvist/ansible-proxmox-apps/issues/4683)) ([f1cf3f8](https://github.com/dryvist/ansible-proxmox-apps/commit/f1cf3f80b8c478d210c998b63ce216e92a097ba7))

## [5.154.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.154.2...v5.154.3) (2026-12-19)


### Bug Fixes

* **postgres:** scope consumer passwords from the host's own consumer list ([#4680](https://github.com/dryvist/ansible-proxmox-apps/issues/4680)) ([8fd4aa1](https://github.com/dryvist/ansible-proxmox-apps/commit/8fd4aa154de19d10e26a1a1d40e1f90d06e43fdf))

## [5.154.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.154.1...v5.154.2) (2026-12-19)


### Bug Fixes

* resolve deadman token from shared checks ([#4676](https://github.com/dryvist/ansible-proxmox-apps/issues/4676)) ([d1cf02a](https://github.com/dryvist/ansible-proxmox-apps/commit/d1cf02ae30824596208aa70ab4d8be97009e8f07))

## [5.154.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.154.0...v5.154.1) (2026-12-19)


### Bug Fixes

* **youtrack:** ensure agent accounts after the projects exist ([#4673](https://github.com/dryvist/ansible-proxmox-apps/issues/4673)) ([8283e28](https://github.com/dryvist/ansible-proxmox-apps/commit/8283e280da3a32b5700927df62d38aee38c11637))

## [5.154.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.153.0...v5.154.0) (2026-12-19)


### Features

* **grafana_stack:** alert on delegation launch failures and stopped spawns ([#4667](https://github.com/dryvist/ansible-proxmox-apps/issues/4667)) ([e3b47a3](https://github.com/dryvist/ansible-proxmox-apps/commit/e3b47a3939d4df6ed636a7d37994675ad42e7dd2))
* **youtrack:** one key per agent service account ([#4592](https://github.com/dryvist/ansible-proxmox-apps/issues/4592)) ([54f1178](https://github.com/dryvist/ansible-proxmox-apps/commit/54f11782886ebabc47f5ff5a1f5cbe1c76ee0480))

## [5.153.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.152.2...v5.153.0) (2026-12-19)


### Features

* **agent_sandbox:** ship dispatcher launch events to the log platform ([#4668](https://github.com/dryvist/ansible-proxmox-apps/issues/4668)) ([b7ced65](https://github.com/dryvist/ansible-proxmox-apps/commit/b7ced65b5e7e9233533a120c430b11bce368b704))

## [5.152.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.152.1...v5.152.2) (2026-12-19)


### Bug Fixes

* **grafana_stack:** report a crash loop only when the last start is recent ([#4664](https://github.com/dryvist/ansible-proxmox-apps/issues/4664)) ([84b7da8](https://github.com/dryvist/ansible-proxmox-apps/commit/84b7da828f51c936c54428e517d165e936dd2d2f))

## [5.152.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.152.0...v5.152.1) (2026-12-19)


### Bug Fixes

* **grafana_stack:** name a grafana crash loop in the verify failure message ([#4661](https://github.com/dryvist/ansible-proxmox-apps/issues/4661)) ([1cc7db3](https://github.com/dryvist/ansible-proxmox-apps/commit/1cc7db3c64a9ee4b06494befa75ea475dd8fb969))
* **grafana_stack:** pin dashboards v1.59.1 and test that its templates load in grafana ([#4658](https://github.com/dryvist/ansible-proxmox-apps/issues/4658)) ([0a974ce](https://github.com/dryvist/ansible-proxmox-apps/commit/0a974cebd316d8d0360352e96792e84bc66774e3))

## [5.152.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.151.2...v5.152.0) (2026-12-19)


### Features

* **youtrack:** turn on time tracking for the agent projects ([#4657](https://github.com/dryvist/ansible-proxmox-apps/issues/4657)) ([2371158](https://github.com/dryvist/ansible-proxmox-apps/commit/237115821dadeada1ce47dac7d3f0e7541915e87))

## [5.151.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.151.1...v5.151.2) (2026-12-19)


### Bug Fixes

* **grafana_stack:** wait out Grafana plugin load before the health verify fails ([#4653](https://github.com/dryvist/ansible-proxmox-apps/issues/4653)) ([6095827](https://github.com/dryvist/ansible-proxmox-apps/commit/6095827146155990169df596bb078ec744b20c7f))
* **grafana_stack:** wait out Grafana's plugin load before the health verify fails ([6095827](https://github.com/dryvist/ansible-proxmox-apps/commit/6095827146155990169df596bb078ec744b20c7f))

## [5.151.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.151.0...v5.151.1) (2026-12-19)


### Bug Fixes

* **agent_sandbox:** allow the package cache host through the egress proxy ([#4651](https://github.com/dryvist/ansible-proxmox-apps/issues/4651)) ([83b003c](https://github.com/dryvist/ansible-proxmox-apps/commit/83b003c918a86a59a405acb4a41ad0c1c0bd303a))

## [5.151.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.150.1...v5.151.0) (2026-12-19)


### Features

* **agent_sandbox:** run nix-agent-sandbox 1.33.0 ([#4646](https://github.com/dryvist/ansible-proxmox-apps/issues/4646)) ([876cf34](https://github.com/dryvist/ansible-proxmox-apps/commit/876cf343b954c66b3c6f483b93c8746e35a0f7ef))

## [5.150.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.150.0...v5.150.1) (2026-12-19)


### Bug Fixes

* **homeassistant:** stop converging Home Assistant from this repository ([#4644](https://github.com/dryvist/ansible-proxmox-apps/issues/4644)) ([c7698ca](https://github.com/dryvist/ansible-proxmox-apps/commit/c7698cabac522166f981a30ad4eda65841f9bda5))

## [5.150.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.149.0...v5.150.0) (2026-12-19)


### Features

* **agent_sandbox:** pass a private-repository allowlist to the dispatcher ([#4639](https://github.com/dryvist/ansible-proxmox-apps/issues/4639)) ([4c3d97e](https://github.com/dryvist/ansible-proxmox-apps/commit/4c3d97ee004bbb74ee4ee511920e362a6b95bb1e))
* **grafana_stack:** alert when a PVE node keeps under 25% RAM or CPU free ([#4636](https://github.com/dryvist/ansible-proxmox-apps/issues/4636)) ([f7f1f49](https://github.com/dryvist/ansible-proxmox-apps/commit/f7f1f4967b1220490b0491a08d1ee6aeb8b755e5))
* **grafana:** alert when a filesystem will fill within 7 days ([#4641](https://github.com/dryvist/ansible-proxmox-apps/issues/4641)) ([fb54b03](https://github.com/dryvist/ansible-proxmox-apps/commit/fb54b0338a2c5f1bc9f30fdadf81b456aadebf0c))
* **prometheus_stack:** scrape per-mode CPU time for the plane host ([#4631](https://github.com/dryvist/ansible-proxmox-apps/issues/4631)) ([056f84e](https://github.com/dryvist/ansible-proxmox-apps/commit/056f84e89ad9917e4f1efa6bf3bce0ccf3de4a8c))
* **youtrack:** move EVAL and TEST onto a declared state bundle ([#4634](https://github.com/dryvist/ansible-proxmox-apps/issues/4634)) ([f1e853d](https://github.com/dryvist/ansible-proxmox-apps/commit/f1e853db76cbb4d632885e85247b3ceeb5d1b304))


### Bug Fixes

* **agent_sandbox:** GitHub download hosts and PyPI cache for sandbox jobs ([#4625](https://github.com/dryvist/ansible-proxmox-apps/issues/4625)) ([61bdc0a](https://github.com/dryvist/ansible-proxmox-apps/commit/61bdc0a4041d20eef6157792d19750878e80e862))
* **github_runner_arc:** look for listener pods in the controller namespace ([#4630](https://github.com/dryvist/ansible-proxmox-apps/issues/4630)) ([fb2b8ce](https://github.com/dryvist/ansible-proxmox-apps/commit/fb2b8ce3da4e38aaa43e332eda69dafef16794b6))
* **github_runner_arc:** name the runner container image and command ([#4628](https://github.com/dryvist/ansible-proxmox-apps/issues/4628)) ([0166696](https://github.com/dryvist/ansible-proxmox-apps/commit/0166696c7ebc75ff4076911bbbfa8ba4acc2ebe5))
* **leantime:** double backslashes in the database password literal ([#4640](https://github.com/dryvist/ansible-proxmox-apps/issues/4640)) ([ab5319a](https://github.com/dryvist/ansible-proxmox-apps/commit/ab5319a5b5d520e7bc0f6f097ff5d6fae7237f5c))
* **upgrade:** gate the weekly guest upgrade by window, batch and health check ([#4635](https://github.com/dryvist/ansible-proxmox-apps/issues/4635)) ([4a2c00c](https://github.com/dryvist/ansible-proxmox-apps/commit/4a2c00c42fb52eeeec8b349aef8011f0d7e2ecf5))
* **youtrack:** attach the agent state bundle through project overrides ([#4637](https://github.com/dryvist/ansible-proxmox-apps/issues/4637)) ([1aad34a](https://github.com/dryvist/ansible-proxmox-apps/commit/1aad34afd7b3a838fdb8a00d159554ffd543d57b))

## [5.149.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.148.0...v5.149.0) (2026-12-19)


### Features

* **observability:** add inventory-driven cAdvisor alerts ([#4612](https://github.com/dryvist/ansible-proxmox-apps/issues/4612)) ([feb165c](https://github.com/dryvist/ansible-proxmox-apps/commit/feb165cce460851c8b4e72065f08a2a5d9526b0a))
* **status-post:** draw status marks from the scale's Slack circles ([#4620](https://github.com/dryvist/ansible-proxmox-apps/issues/4620)) ([5c0aacb](https://github.com/dryvist/ansible-proxmox-apps/commit/5c0aacb2538b9bcdc7197acb28ee045136efff34))

## [5.148.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.147.1...v5.148.0) (2026-12-19)


### Features

* **postgres:** add catalog database consumers ([#4611](https://github.com/dryvist/ansible-proxmox-apps/issues/4611)) ([999d243](https://github.com/dryvist/ansible-proxmox-apps/commit/999d2439cbeb4d3728d8e80756ca689d9d1cec6d))


### Bug Fixes

* **inventory:** load every configured apps ingress object ([#4616](https://github.com/dryvist/ansible-proxmox-apps/issues/4616)) ([67a5fbb](https://github.com/dryvist/ansible-proxmox-apps/commit/67a5fbbf994be3a523e334211cd1e767525e3110))
* **status-post:** one title, one dashboard link, eight lines ([#4609](https://github.com/dryvist/ansible-proxmox-apps/issues/4609)) ([c9d0f35](https://github.com/dryvist/ansible-proxmox-apps/commit/c9d0f35b649339c9fd605a5f4937b198482a9032))
* **status:** respect catalog health probes ([#4615](https://github.com/dryvist/ansible-proxmox-apps/issues/4615)) ([128f286](https://github.com/dryvist/ansible-proxmox-apps/commit/128f286511299652beebdb8785d7a30b47bd2ed9))

## [5.147.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.147.0...v5.147.1) (2026-12-18)


### Bug Fixes

* **status_stack:** one deadman endpoint per host ([#4610](https://github.com/dryvist/ansible-proxmox-apps/issues/4610)) ([f7a5248](https://github.com/dryvist/ansible-proxmox-apps/commit/f7a52489acadced27af2403d3cd770e0a23f9bc2))

## [5.147.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.146.1...v5.147.0) (2026-12-18)


### Features

* **cribl-packs:** resolve pinned Dispensary packs into the mirror manifest ([#4583](https://github.com/dryvist/ansible-proxmox-apps/issues/4583)) ([e17e8cf](https://github.com/dryvist/ansible-proxmox-apps/commit/e17e8cf571b8898779c63f49a60ba47f3009c24d))
* **cribl-packs:** upload pinned Dispensary packs to the mirror ([#4587](https://github.com/dryvist/ansible-proxmox-apps/issues/4587)) ([1a1b26c](https://github.com/dryvist/ansible-proxmox-apps/commit/1a1b26c970feb81ab27ae171706f076e28f87783))
* **ingress:** accept an optional application route inventory ([#4604](https://github.com/dryvist/ansible-proxmox-apps/issues/4604)) ([f0ef85d](https://github.com/dryvist/ansible-proxmox-apps/commit/f0ef85da3e6f54b7e09476bbe4eac6bc2b6f7dc0))
* **node-exporter:** export Hermes unit state ([#4573](https://github.com/dryvist/ansible-proxmox-apps/issues/4573)) ([f7c73ab](https://github.com/dryvist/ansible-proxmox-apps/commit/f7c73ab3fc5cad91a78f50e46570a9c8503057db))
* **ntfy:** add a critical topic routed to its own Slack channel ([#4590](https://github.com/dryvist/ansible-proxmox-apps/issues/4590)) ([1502cbc](https://github.com/dryvist/ansible-proxmox-apps/commit/1502cbc9a1162859954382642bb718b6596037b4))
* **youtrack:** add closure-log app ([#4594](https://github.com/dryvist/ansible-proxmox-apps/issues/4594)) ([184c0d4](https://github.com/dryvist/ansible-proxmox-apps/commit/184c0d41cccc833591119dda52b0fd256b02e06c))
* **youtrack:** declare agent acceptance project ([#4601](https://github.com/dryvist/ansible-proxmox-apps/issues/4601)) ([361320b](https://github.com/dryvist/ansible-proxmox-apps/commit/361320b052c6fc72b9a3853dfb99e17d145648ad))
* **youtrack:** enable the agent role, clerk and closure log ([#4595](https://github.com/dryvist/ansible-proxmox-apps/issues/4595)) ([32e8c45](https://github.com/dryvist/ansible-proxmox-apps/commit/32e8c45a63e9d922cb5373c7c8f872d7317a2dee))
* **youtrack:** re-create only the clerk token on request ([#4600](https://github.com/dryvist/ansible-proxmox-apps/issues/4600)) ([c63e81f](https://github.com/dryvist/ansible-proxmox-apps/commit/c63e81fddf9b0b84a6f2721d8cda6adf4d4f710f))
* **youtrack:** YouTrack clerk service account and key ([#4593](https://github.com/dryvist/ansible-proxmox-apps/issues/4593)) ([5f7d300](https://github.com/dryvist/ansible-proxmox-apps/commit/5f7d3005df72e3cc3b0b041831c1c12cce09c674))


### Bug Fixes

* **github_runner:** reclaim unused named CI volumes ([#4605](https://github.com/dryvist/ansible-proxmox-apps/issues/4605)) ([9e0892a](https://github.com/dryvist/ansible-proxmox-apps/commit/9e0892a94d44d8f9043e7d89de2e8ff0be022c75))
* **hatchet_docker:** map the work-loop worker keys from their stored field names ([#4579](https://github.com/dryvist/ansible-proxmox-apps/issues/4579)) ([3d8e17d](https://github.com/dryvist/ansible-proxmox-apps/commit/3d8e17d2b451a80868389c27599fb51a725706d4))
* **hatchet_docker:** port the work-loop worker to hatchet-sdk v2 ([#4606](https://github.com/dryvist/ansible-proxmox-apps/issues/4606)) ([e462b80](https://github.com/dryvist/ansible-proxmox-apps/commit/e462b80b699b84e072c101da2c8a61a8f134e60d))
* **immich:** reach Valkey and machine learning by guest name ([#4588](https://github.com/dryvist/ansible-proxmox-apps/issues/4588)) ([19ac303](https://github.com/dryvist/ansible-proxmox-apps/commit/19ac303fb4bd1571f4da4dce7ffc9b054ddc7987))
* **molecule:** stop runs leaking volumes and loop devices onto runners ([#4598](https://github.com/dryvist/ansible-proxmox-apps/issues/4598)) ([d6382d5](https://github.com/dryvist/ansible-proxmox-apps/commit/d6382d57e8225e2af4eb75368d6e5d3ea334df34))
* **ntfy:** post routed topics only to their own Slack channel ([#4591](https://github.com/dryvist/ansible-proxmox-apps/issues/4591)) ([4b4d8b4](https://github.com/dryvist/ansible-proxmox-apps/commit/4b4d8b4893b2049ffe81713fc3848d8bed151267))
* **ntfy:** single-quote the Slack post template in the forwarder env file ([#4589](https://github.com/dryvist/ansible-proxmox-apps/issues/4589)) ([b4e05a4](https://github.com/dryvist/ansible-proxmox-apps/commit/b4e05a4c71a7fc506ba165066151fddb250f8f1b))
* **object-storage:** tune RustFS drive timeouts for rotational storage ([#4585](https://github.com/dryvist/ansible-proxmox-apps/issues/4585)) ([34945fa](https://github.com/dryvist/ansible-proxmox-apps/commit/34945fae1f0c2bb09a97da3d3bfd2fe376409101))
* **openbao-secrets:** fetch only the in-scope watchdog groups domains ([#4603](https://github.com/dryvist/ansible-proxmox-apps/issues/4603)) ([c6a072d](https://github.com/dryvist/ansible-proxmox-apps/commit/c6a072d316e582a6557557da20f13cae449b23ab))
* **openbao:** list the role's splunk phase tag in the include ([#4582](https://github.com/dryvist/ansible-proxmox-apps/issues/4582)) ([32bcca5](https://github.com/dryvist/ansible-proxmox-apps/commit/32bcca580ea818b350feee06c504ebeb09315521))
* **tests:** remove object_storage_env.yml import from verify_templates.yml ([#4586](https://github.com/dryvist/ansible-proxmox-apps/issues/4586)) ([4930671](https://github.com/dryvist/ansible-proxmox-apps/commit/4930671a02519d36d3e241901414e1226a426b05))
* **youtrack:** give the clerk account the built-in Contributor role ([#4596](https://github.com/dryvist/ansible-proxmox-apps/issues/4596)) ([ecbe595](https://github.com/dryvist/ansible-proxmox-apps/commit/ecbe595e20b6d881d1f0914d7b41574da909cdab))
* **youtrack:** stop the clerk block's validate_certs template loop ([#4597](https://github.com/dryvist/ansible-proxmox-apps/issues/4597)) ([3eacb33](https://github.com/dryvist/ansible-proxmox-apps/commit/3eacb33ec5ac52c0a2e5d030e22065ec095f4602))
* **youtrack:** use scoped admin API token ([#4602](https://github.com/dryvist/ansible-proxmox-apps/issues/4602)) ([43be897](https://github.com/dryvist/ansible-proxmox-apps/commit/43be8973e3495d035574f59153765ef85154ab07))

## [5.146.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.146.0...v5.146.1) (2026-12-14)


### Bug Fixes

* **postgres:** pin the shared cluster's PostgreSQL major ([#4576](https://github.com/dryvist/ansible-proxmox-apps/issues/4576)) ([745bc1d](https://github.com/dryvist/ansible-proxmox-apps/commit/745bc1da919e6bad92ced0654cc5c83b93f49545))

## [5.146.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.145.0...v5.146.0) (2026-12-14)


### Features

* **agent:** zcode run j-9aa3e5df83441ff7 ([01bea11](https://github.com/dryvist/ansible-proxmox-apps/commit/01bea11eec7430286b531b5cd9d1fc06d9b52e17))
* **node-exporter:** scrape the Splunk virtual machines ([#4569](https://github.com/dryvist/ansible-proxmox-apps/issues/4569)) ([01bea11](https://github.com/dryvist/ansible-proxmox-apps/commit/01bea11eec7430286b531b5cd9d1fc06d9b52e17))

## [5.145.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.144.0...v5.145.0) (2026-12-14)


### Features

* **immich:** run server, machine learning and Valkey as separate guests ([#4567](https://github.com/dryvist/ansible-proxmox-apps/issues/4567)) ([f7a9e94](https://github.com/dryvist/ansible-proxmox-apps/commit/f7a9e94731a1950013e6a19ed71400f537f5e911))

## [5.144.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.143.0...v5.144.0) (2026-12-14)


### Features

* **hatchet_docker:** add the dev-job workflow to the work loop ([#4561](https://github.com/dryvist/ansible-proxmox-apps/issues/4561)) ([e348542](https://github.com/dryvist/ansible-proxmox-apps/commit/e3485427b7dd7f3d1483b9ffafc5427bb95dfd2a))


### Bug Fixes

* **postgres:** give the immich database pgvector instead of VectorChord ([#4564](https://github.com/dryvist/ansible-proxmox-apps/issues/4564)) ([b38f396](https://github.com/dryvist/ansible-proxmox-apps/commit/b38f3963a90a66edaa363cf0e25e4db86e092c84))

## [5.143.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.142.0...v5.143.0) (2026-12-14)


### Features

* **postgres:** add VectorChord and the Immich database to the shared cluster ([#4556](https://github.com/dryvist/ansible-proxmox-apps/issues/4556)) ([d06133e](https://github.com/dryvist/ansible-proxmox-apps/commit/d06133ee78b783c0fef96151b2284f6610e36d46))

## [5.142.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.141.0...v5.142.0) (2026-12-14)


### Features

* **homeassistant:** deploy the collection's companion services behind opt-in flags ([#4552](https://github.com/dryvist/ansible-proxmox-apps/issues/4552)) ([137a3a7](https://github.com/dryvist/ansible-proxmox-apps/commit/137a3a7fc718b809ed2355777216b9692df64c04))

## [5.141.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.140.1...v5.141.0) (2026-12-14)


### Features

* **traefik:** offer the X25519MLKEM768 hybrid TLS group first ([#4549](https://github.com/dryvist/ansible-proxmox-apps/issues/4549)) ([5d7e4d1](https://github.com/dryvist/ansible-proxmox-apps/commit/5d7e4d117d9ca866b10e5afd118960f0129923a1))

## [5.140.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.140.0...v5.140.1) (2026-12-13)


### Bug Fixes

* restart Nautobot and devpi-server when their packages change ([#4544](https://github.com/dryvist/ansible-proxmox-apps/issues/4544)) ([963f9bc](https://github.com/dryvist/ansible-proxmox-apps/commit/963f9bccf4ace41791090296cd11c77a8f7e0948))

## [5.140.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.139.0...v5.140.0) (2026-12-13)


### Features

* **nautobot:** sign in through Authelia OIDC ([#4543](https://github.com/dryvist/ansible-proxmox-apps/issues/4543)) ([6423904](https://github.com/dryvist/ansible-proxmox-apps/commit/64239045268280d8c3f84246e69d2b34868bb0dc))

## [5.139.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.138.0...v5.139.0) (2026-12-13)


### Features

* **grafana_stack:** add capacity and upgrade alerts ([#4540](https://github.com/dryvist/ansible-proxmox-apps/issues/4540)) ([669057e](https://github.com/dryvist/ansible-proxmox-apps/commit/669057ec9b24a25b89469d383e0164394a6cc991))

## [5.138.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.137.0...v5.138.0) (2026-12-13)


### Features

* **homeassistant:** pass the API token and check URL to the collection role ([#4537](https://github.com/dryvist/ansible-proxmox-apps/issues/4537)) ([1a7392c](https://github.com/dryvist/ansible-proxmox-apps/commit/1a7392c4ea8879c4e3abb9fa430ee1a67ee0e78f))

## [5.137.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.136.0...v5.137.0) (2026-12-13)


### Features

* **homeassistant:** consume the jacobpevans.home_assistant collection ([#4528](https://github.com/dryvist/ansible-proxmox-apps/issues/4528)) ([b210834](https://github.com/dryvist/ansible-proxmox-apps/commit/b210834f4fdeee2713e03c730a32a3bb48fb5a63))


### Bug Fixes

* **homeassistant:** run Docker on overlay2 instead of fuse-overlayfs ([#4534](https://github.com/dryvist/ansible-proxmox-apps/issues/4534)) ([dfa8b68](https://github.com/dryvist/ansible-proxmox-apps/commit/dfa8b683787b6c6e7d73ccc24763cc6c0f3e1a92))

## [5.136.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.135.0...v5.136.0) (2026-12-13)


### Features

* **ssh_ca_trust:** prefer post-quantum hybrid KEX in the shared CA drop-in ([#4527](https://github.com/dryvist/ansible-proxmox-apps/issues/4527)) ([76c1daa](https://github.com/dryvist/ansible-proxmox-apps/commit/76c1daac7460d3223063b0d677d373d5172cb1d6))

## [5.135.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.134.0...v5.135.0) (2026-12-13)


### Features

* **agent:** opencode-qwen run j-d57aef63366f1b30 ([796f068](https://github.com/dryvist/ansible-proxmox-apps/commit/796f0686f1dae015d62ac800a76238879dbab130))


### Bug Fixes

* **tests:** check Donna's rendered OpenBao policy instead of its template text ([#4529](https://github.com/dryvist/ansible-proxmox-apps/issues/4529)) ([796f068](https://github.com/dryvist/ansible-proxmox-apps/commit/796f0686f1dae015d62ac800a76238879dbab130))

## [5.134.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.133.1...v5.134.0) (2026-12-13)


### Features

* **vikunja:** give every roster agent its own top-level board ([#4465](https://github.com/dryvist/ansible-proxmox-apps/issues/4465)) ([fbf1cc7](https://github.com/dryvist/ansible-proxmox-apps/commit/fbf1cc7d2d05973986a928ca1efb46abc1bb0240))

## [5.133.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.133.0...v5.133.1) (2026-12-12)


### Bug Fixes

* **status-post:** render one status mark from the shared metric scale ([#4472](https://github.com/dryvist/ansible-proxmox-apps/issues/4472)) ([636a639](https://github.com/dryvist/ansible-proxmox-apps/commit/636a639381be54d6b08c06a79614ec7344d221a2))

## [5.133.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.132.4...v5.133.0) (2026-12-12)


### Features

* **agent:** opencode-qwen run j-eb368b8f3d086016 ([59092f7](https://github.com/dryvist/ansible-proxmox-apps/commit/59092f76a98ab4ef4d53fb007affe797aa0f063a))
* **agent:** opencode-qwen run j-f4a7911da0df2e50 ([157e768](https://github.com/dryvist/ansible-proxmox-apps/commit/157e76861072e5c5edb9c37de8c44e131d6f2819))

## [5.132.4](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.132.3...v5.132.4) (2026-12-12)


### Bug Fixes

* **agent_sandbox:** pin agent image with the ZCode 4 credential secret ([#4513](https://github.com/dryvist/ansible-proxmox-apps/issues/4513)) ([fc82a65](https://github.com/dryvist/ansible-proxmox-apps/commit/fc82a655c1c02734d33523b25a8e45ed775e8756))

## [5.132.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.132.2...v5.132.3) (2026-12-12)


### Bug Fixes

* **agent_sandbox:** pin the agent image from its new package ([#4507](https://github.com/dryvist/ansible-proxmox-apps/issues/4507)) ([5a63efc](https://github.com/dryvist/ansible-proxmox-apps/commit/5a63efcdbcc8760a101ab029825ad037a14a8cae))

## [5.132.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.132.1...v5.132.2) (2026-12-12)


### Bug Fixes

* **ci:** run the merge gate even when the run is cancelled ([#4506](https://github.com/dryvist/ansible-proxmox-apps/issues/4506)) ([17a11c7](https://github.com/dryvist/ansible-proxmox-apps/commit/17a11c721d6e647ac7d73397c107727612e668fb))

## [5.132.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.132.0...v5.132.1) (2026-12-12)


### Bug Fixes

* **guests:** exclude NixOS and unmanaged guests from Debian plays ([#4503](https://github.com/dryvist/ansible-proxmox-apps/issues/4503)) ([5ef742f](https://github.com/dryvist/ansible-proxmox-apps/commit/5ef742f2227a85df935550ca4a0001ad0aab0466))

## [5.132.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.131.4...v5.132.0) (2026-12-12)


### Features

* **homebox:** converge from the jacobpevans.homebox collection ([#4497](https://github.com/dryvist/ansible-proxmox-apps/issues/4497)) ([4d995b0](https://github.com/dryvist/ansible-proxmox-apps/commit/4d995b060378cb5796f00bdf7486539cd7f58ce6))

## [5.131.4](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.131.3...v5.131.4) (2026-12-11)


### Bug Fixes

* **agent_sandbox:** do not count API errors as a ZCode first response ([#4492](https://github.com/dryvist/ansible-proxmox-apps/issues/4492)) ([ecade17](https://github.com/dryvist/ansible-proxmox-apps/commit/ecade176117ae6475c7df8ee78805e8d6429cb47))

## [5.131.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.131.2...v5.131.3) (2026-12-11)


### Bug Fixes

* **agent_sandbox:** fail ZCode jobs fast when the model never answers ([#4488](https://github.com/dryvist/ansible-proxmox-apps/issues/4488)) ([4d73a0c](https://github.com/dryvist/ansible-proxmox-apps/commit/4d73a0c73ddb0036d4c9ccd98150edb1acddb1e6))
* **vikunja:** give each user a 300-request-per-minute API budget ([#4486](https://github.com/dryvist/ansible-proxmox-apps/issues/4486)) ([8a97f9d](https://github.com/dryvist/ansible-proxmox-apps/commit/8a97f9dd4bc2d85d52d391bcafd1cc41f3e66912))

## [5.131.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.131.1...v5.131.2) (2026-12-11)


### Bug Fixes

* **inventory:** keep NixOS guests out of the Debian baseline plays ([#4485](https://github.com/dryvist/ansible-proxmox-apps/issues/4485)) ([7034643](https://github.com/dryvist/ansible-proxmox-apps/commit/70346436f587ae3cb2051ce92621e9295230f136))

## [5.131.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.131.0...v5.131.1) (2026-12-11)


### Bug Fixes

* **grafana:** read the plugin manifest in check mode ([#4482](https://github.com/dryvist/ansible-proxmox-apps/issues/4482)) ([1dd5234](https://github.com/dryvist/ansible-proxmox-apps/commit/1dd5234ca290491fce02c40f3ec63cadafae4e78))

## [5.131.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.130.3...v5.131.0) (2026-12-11)


### Features

* **grafana:** install mirrored plugins at pinned versions ([#4476](https://github.com/dryvist/ansible-proxmox-apps/issues/4476)) ([0eb5932](https://github.com/dryvist/ansible-proxmox-apps/commit/0eb59324a5a4e53a7c07582e7e87c737e08dbb21))

## [5.130.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.130.2...v5.130.3) (2026-12-11)


### Bug Fixes

* **grafana_stack:** group alerts by rule and folder ([#4477](https://github.com/dryvist/ansible-proxmox-apps/issues/4477)) ([7270018](https://github.com/dryvist/ansible-proxmox-apps/commit/72700182a73b9a6928ba4e445568d772788f9365))

## [5.130.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.130.1...v5.130.2) (2026-12-11)


### Bug Fixes

* **prometheus:** scrape only guests the loaded exporter groups contain ([#4464](https://github.com/dryvist/ansible-proxmox-apps/issues/4464)) ([17f1606](https://github.com/dryvist/ansible-proxmox-apps/commit/17f16060ea46afca8c8e1c42da9efa2ca9baa0a7))
* **vikunja:** let the writer tier reach the inbox and domain projects ([#4473](https://github.com/dryvist/ansible-proxmox-apps/issues/4473)) ([7836c47](https://github.com/dryvist/ansible-proxmox-apps/commit/7836c47b3691df88f60b4718ebc7efc3c1b8eaef))

## [5.130.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.130.0...v5.130.1) (2026-12-11)


### Bug Fixes

* **prometheus:** scrape guests at their inventory address and keep the pve_node label ([#4467](https://github.com/dryvist/ansible-proxmox-apps/issues/4467)) ([5dbdf7d](https://github.com/dryvist/ansible-proxmox-apps/commit/5dbdf7d396729571eccf3917c3a6b69fe4fd20d5))

## [5.130.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.129.1...v5.130.0) (2026-12-11)


### Features

* **playbooks:** mirror an explicit list of Grafana plugins beside the rule selection ([#4466](https://github.com/dryvist/ansible-proxmox-apps/issues/4466)) ([4b58dc6](https://github.com/dryvist/ansible-proxmox-apps/commit/4b58dc65de472e808a8728ebce947745cd89af8f))

## [5.129.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.129.0...v5.129.1) (2026-12-11)


### Bug Fixes

* **status-posts:** count vLLM running requests in the GPU report ([#4460](https://github.com/dryvist/ansible-proxmox-apps/issues/4460)) ([cc31227](https://github.com/dryvist/ansible-proxmox-apps/commit/cc312276e783637346578b02dd37bcce7653dfff))

## [5.129.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.128.1...v5.129.0) (2026-12-11)


### Features

* **prometheus_stack:** write every series to the metrics store directly ([#4456](https://github.com/dryvist/ansible-proxmox-apps/issues/4456)) ([a5f4952](https://github.com/dryvist/ansible-proxmox-apps/commit/a5f49523250a3de2c5ea71fb87020436ba1f3fdc))

## [5.128.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.128.0...v5.128.1) (2026-12-10)


### Bug Fixes

* **grafana:** route the infra scrape-target-down rules at warning severity ([#4453](https://github.com/dryvist/ansible-proxmox-apps/issues/4453)) ([6a22d27](https://github.com/dryvist/ansible-proxmox-apps/commit/6a22d275df959a632f0a4a0ac2a0bf6443e8f665))
* **prometheus:** scrape guests via the ingress domain and label them with pve_node ([#4437](https://github.com/dryvist/ansible-proxmox-apps/issues/4437)) ([c379b71](https://github.com/dryvist/ansible-proxmox-apps/commit/c379b71375a4541d79ecc98e132bc82446de8ac3))

## [5.128.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.127.1...v5.128.0) (2026-12-10)


### Features

* **playbooks:** mirror catalog Grafana plugins into object storage ([#4443](https://github.com/dryvist/ansible-proxmox-apps/issues/4443)) ([9d7916f](https://github.com/dryvist/ansible-proxmox-apps/commit/9d7916fad1f74b8e76a673d35ba6003238087fa1))

## [5.127.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.127.0...v5.127.1) (2026-12-10)


### Bug Fixes

* **grafana:** enable the metrics query proxy ([#4448](https://github.com/dryvist/ansible-proxmox-apps/issues/4448)) ([cf4d817](https://github.com/dryvist/ansible-proxmox-apps/commit/cf4d817a6426fab49987ae6785f568109f9a5340))

## [5.127.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.126.1...v5.127.0) (2026-12-09)


### Features

* **ingress:** serve public ingress through a Cloudflare tunnel ([#4322](https://github.com/dryvist/ansible-proxmox-apps/issues/4322)) ([33ef41c](https://github.com/dryvist/ansible-proxmox-apps/commit/33ef41c0d44521dba4e23faac8e46be3e30d5082))

## [5.126.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.126.0...v5.126.1) (2026-12-09)


### Bug Fixes

* **zammad:** read the incident seed domain from the environment ([#4439](https://github.com/dryvist/ansible-proxmox-apps/issues/4439)) ([8fde47e](https://github.com/dryvist/ansible-proxmox-apps/commit/8fde47e18c7315348c5f2fc70e103f0c6c116f35))

## [5.126.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.125.1...v5.126.0) (2026-12-09)


### Features

* **agent_sandbox:** count workspace changes as progress and size job limits by model ([#4438](https://github.com/dryvist/ansible-proxmox-apps/issues/4438)) ([50f489a](https://github.com/dryvist/ansible-proxmox-apps/commit/50f489ab391bf5cf5b16ccc9d4a7afea89365c58))

## [5.125.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.125.0...v5.125.1) (2026-12-09)


### Bug Fixes

* **grafana_stack:** wait 15 minutes before the router fallback rate alert fires. ([#4393](https://github.com/dryvist/ansible-proxmox-apps/issues/4393)) ([e000472](https://github.com/dryvist/ansible-proxmox-apps/commit/e000472d6d74281be2d7b5d6fafc8d003626d048))

## [5.125.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.124.1...v5.125.0) (2026-12-08)


### Features

* **status-post:** grade status-line marks on a seven-step scale by share of target ([#4432](https://github.com/dryvist/ansible-proxmox-apps/issues/4432)) ([63a1b43](https://github.com/dryvist/ansible-proxmox-apps/commit/63a1b4391d3c5327620724761600323044548e3a))

## [5.124.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.124.0...v5.124.1) (2026-12-08)


### Bug Fixes

* **agent_sandbox:** fail ZCode jobs stuck on refresh diagnostics ([#4429](https://github.com/dryvist/ansible-proxmox-apps/issues/4429)) ([36ab39f](https://github.com/dryvist/ansible-proxmox-apps/commit/36ab39fc51ff7cc8511c72367d2e6a41cd364d9e))

## [5.124.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.123.1...v5.124.0) (2026-12-07)


### Features

* **hatchet_docker:** enable the work-loop worker and log each event to stdout ([#4370](https://github.com/dryvist/ansible-proxmox-apps/issues/4370)) ([6f3d978](https://github.com/dryvist/ansible-proxmox-apps/commit/6f3d9784336c35a638506f4361ede41a25bc2066))

## [5.123.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.123.0...v5.123.1) (2026-12-07)


### Bug Fixes

* **object_storage:** pin RustFS to 1.0.6 and skip 1.0.7 ([#4424](https://github.com/dryvist/ansible-proxmox-apps/issues/4424)) ([9655afa](https://github.com/dryvist/ansible-proxmox-apps/commit/9655afaa3090cc39b81b5ff8f7bbcdbb9b50ebb0))

## [5.123.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.122.1...v5.123.0) (2026-12-07)


### Features

* **cribl_stream:** keep a prefix of long Codex session text fields on the Splunk leg ([#4411](https://github.com/dryvist/ansible-proxmox-apps/issues/4411)) ([693ff6a](https://github.com/dryvist/ansible-proxmox-apps/commit/693ff6a2feaeb61751e6b51835a4b13ad9c9383a))

## [5.122.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.122.0...v5.122.1) (2026-12-07)


### Bug Fixes

* **github_runner_arc:** converge k3s in a play scoped to ARC hosts ([#4412](https://github.com/dryvist/ansible-proxmox-apps/issues/4412)) ([13cd802](https://github.com/dryvist/ansible-proxmox-apps/commit/13cd8024c08bf119bb5a85b8f8574738e658f007))

## [5.122.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.121.0...v5.122.0) (2026-12-07)


### Features

* **agent:** autonomous opencode-local run j-dcafeb02718407f0 ([#3749](https://github.com/dryvist/ansible-proxmox-apps/issues/3749)) ([d2664d1](https://github.com/dryvist/ansible-proxmox-apps/commit/d2664d174e7a4187b2d64229829468d11b17a98f))
* **agent:** opencode-local run j-dcafeb02718407f0 ([d2664d1](https://github.com/dryvist/ansible-proxmox-apps/commit/d2664d174e7a4187b2d64229829468d11b17a98f))
* **agent:** opencode-qwen run j-1310ace555eb67eb ([9f9c6da](https://github.com/dryvist/ansible-proxmox-apps/commit/9f9c6da55c9e48a9fcdfbdf74d98bc24d68eb9cf))
* **agent:** opencode-qwen run j-56c380f490ece2a9 ([19f690b](https://github.com/dryvist/ansible-proxmox-apps/commit/19f690bf79dfefb6b93e37f61dd2ccc5a5c8869c))
* **agent:** opencode-qwen run j-defb1761eba5a9f3 ([bbaef1a](https://github.com/dryvist/ansible-proxmox-apps/commit/bbaef1acded03470e8a896fedff0f969e2a573d6))
* **agent:** qwen-code run j-eb47780fadab1875 ([5549b86](https://github.com/dryvist/ansible-proxmox-apps/commit/5549b8699016f92c8c347be901acabcaac7ec862))
* **agent:** zcode run j-4f91478278eeab31 ([0fb08ba](https://github.com/dryvist/ansible-proxmox-apps/commit/0fb08bad6dd24e416dd2dc266d95e3cc1e70c6df))
* **agent:** zcode run j-5c952065200a0b21 ([4d5e441](https://github.com/dryvist/ansible-proxmox-apps/commit/4d5e4417874be5d04a6fc8717501358d64132403))
* **agent:** zcode run j-b94b1a22d7a5d81f ([e2a85e3](https://github.com/dryvist/ansible-proxmox-apps/commit/e2a85e335ead1a998a61e02ac359dd1b76cbd5fc))
* **ci:** replace the CI Fix caller with a dispatch-only OpenHands caller ([#3764](https://github.com/dryvist/ansible-proxmox-apps/issues/3764)) ([8929598](https://github.com/dryvist/ansible-proxmox-apps/commit/8929598b629e9a72affb6a7bcb22d4c82abf3db0))
* **cribl_edge:** keep every traefik access line ([#4403](https://github.com/dryvist/ansible-proxmox-apps/issues/4403)) ([508b051](https://github.com/dryvist/ansible-proxmox-apps/commit/508b051a3a9edfd7ef48d71beb9f7a52b62263d4))
* **cribl_stream:** derive Hermes model-call and Hindsight metrics from logs ([#4292](https://github.com/dryvist/ansible-proxmox-apps/issues/4292)) ([41d13dd](https://github.com/dryvist/ansible-proxmox-apps/commit/41d13dd81698f1019ac89a524ad6cc1e630231d7))
* **cribl_stream:** drop listed AI inputs on the ai_stamp Splunk leg ([#4416](https://github.com/dryvist/ansible-proxmox-apps/issues/4416)) ([4d76e68](https://github.com/dryvist/ansible-proxmox-apps/commit/4d76e685fd91d30181ecd3aa7578e17096953087))
* **cribl_stream:** enable the GitHub Actions metrics collector by default ([#4293](https://github.com/dryvist/ansible-proxmox-apps/issues/4293)) ([7eeb065](https://github.com/dryvist/ansible-proxmox-apps/commit/7eeb0657365929e58f90ac40d661cdc35c7f2808))
* **cribl_stream:** roll up OTel metrics and thin scrapes on the Splunk leg ([#4378](https://github.com/dryvist/ansible-proxmox-apps/issues/4378)) ([a6c6421](https://github.com/dryvist/ansible-proxmox-apps/commit/a6c64217d2f2ad4e45573c7ee2907647bc570b8c))
* **cribl_stream:** suppress repeating lines on the Langfuse container log input ([#4398](https://github.com/dryvist/ansible-proxmox-apps/issues/4398)) ([d689c48](https://github.com/dryvist/ansible-proxmox-apps/commit/d689c483ed2255b9eead0789da634d3299ffe6b4))
* **cribl:** count Hermes cron runs as VictoriaMetrics metrics ([#3771](https://github.com/dryvist/ansible-proxmox-apps/issues/3771)) ([c93f862](https://github.com/dryvist/ansible-proxmox-apps/commit/c93f862904557b274d74280d887950a41725dfc8))
* **cribl:** publish Hermes run outcomes as a gauge sample per run ([#3804](https://github.com/dryvist/ansible-proxmox-apps/issues/3804)) ([fbed6f8](https://github.com/dryvist/ansible-proxmox-apps/commit/fbed6f86d71c4489f9d51b14ffd346ad8d915041))
* **cribl:** publish the Hermes cron job profile gauge ([#3783](https://github.com/dryvist/ansible-proxmox-apps/issues/3783)) ([33e91d7](https://github.com/dryvist/ansible-proxmox-apps/commit/33e91d7d02613d605a9bbfcfc1caf6d6702112b2))
* **github_runner_arc:** enterprise target and a list of scale sets ([#4301](https://github.com/dryvist/ansible-proxmox-apps/issues/4301)) ([1b2e914](https://github.com/dryvist/ansible-proxmox-apps/commit/1b2e914689ceb3cf121b0acbebbb42ccf69cc52b))
* **github_runner:** add runner_prune_now and runner_container_audit tag paths ([#3917](https://github.com/dryvist/ansible-proxmox-apps/issues/3917)) ([53ae004](https://github.com/dryvist/ansible-proxmox-apps/commit/53ae004bcd963d1edd8a8156506c48e5607a3046))
* **github_runner:** general pools for extra organizations ([#3995](https://github.com/dryvist/ansible-proxmox-apps/issues/3995)) ([2eb868f](https://github.com/dryvist/ansible-proxmox-apps/commit/2eb868f799cfadce80ea485915081d72cdbb0613))
* **github_runner:** register the main pool at enterprise scope when configured ([#4298](https://github.com/dryvist/ansible-proxmox-apps/issues/4298)) ([b8f1716](https://github.com/dryvist/ansible-proxmox-apps/commit/b8f1716fe90366c0b3836c0407594609552869d3))
* **github_runner:** remove named containers and prove review runner labels ([#3928](https://github.com/dryvist/ansible-proxmox-apps/issues/3928)) ([0634d6d](https://github.com/dryvist/ansible-proxmox-apps/commit/0634d6d5ce2e8ae06a255d2fc4dfdff8679c182e))
* **github-runner-arc:** declare the scale sets for the second CI guest ([#4304](https://github.com/dryvist/ansible-proxmox-apps/issues/4304)) ([b2bb1c5](https://github.com/dryvist/ansible-proxmox-apps/commit/b2bb1c57327181256b68ba34d6fb5965951f828d))
* **github-runner-arc:** give the enterprise token to the scale sets only ([#4349](https://github.com/dryvist/ansible-proxmox-apps/issues/4349)) ([5440b60](https://github.com/dryvist/ansible-proxmox-apps/commit/5440b6088fca7d405b033baf51f452cf466ea9f7))
* **github-runner:** grow the review pool on the second CI guest ([#3823](https://github.com/dryvist/ansible-proxmox-apps/issues/3823)) ([1644721](https://github.com/dryvist/ansible-proxmox-apps/commit/16447212776cf1cff27138f28f4604071bd514a8))
* **glance:** show Mac and per-model memory, and fetch the llama.cpp dashboard ([#3979](https://github.com/dryvist/ansible-proxmox-apps/issues/3979)) ([a0ef2e2](https://github.com/dryvist/ansible-proxmox-apps/commit/a0ef2e2f1757a2fed220e6d598a29462b9f08ee3))
* **grafana_stack:** add a read-only grafana_alert_status tag ([#4226](https://github.com/dryvist/ansible-proxmox-apps/issues/4226)) ([b2f7995](https://github.com/dryvist/ansible-proxmox-apps/commit/b2f799597b7ceafca7402fc9b93d6fffcc1d9c06))
* **grafana_stack:** add an on-demand grafana_stack_restart tag ([#4224](https://github.com/dryvist/ansible-proxmox-apps/issues/4224)) ([8d9baff](https://github.com/dryvist/ansible-proxmox-apps/commit/8d9baff56a64687065ffe06ff2829e5012377e91))
* **grafana_stack:** add an optional read-only metrics reader to vmauth ([#4042](https://github.com/dryvist/ansible-proxmox-apps/issues/4042)) ([9ddabe8](https://github.com/dryvist/ansible-proxmox-apps/commit/9ddabe8d29e2e063ceeee66f5ccc212dc04c86c7))
* **grafana_stack:** alert on Hermes gateway and cron scheduler health ([#4025](https://github.com/dryvist/ansible-proxmox-apps/issues/4025)) ([2b50f30](https://github.com/dryvist/ansible-proxmox-apps/commit/2b50f308057af0ccb5cdf25d00b67aba8742ec0f))
* **grafana_stack:** deploy the OpenHands automation-run alert from grafana-dashboards v1.52.0 ([#4231](https://github.com/dryvist/ansible-proxmox-apps/issues/4231)) ([a508ab7](https://github.com/dryvist/ansible-proxmox-apps/commit/a508ab77bf0ab0364b8c63ca8e946e3bff5b7a31))
* **grafana_stack:** deploy the OpenHands delivery alert from grafana-dashboards v1.51.0 ([#4220](https://github.com/dryvist/ansible-proxmox-apps/issues/4220)) ([b6acd77](https://github.com/dryvist/ansible-proxmox-apps/commit/b6acd77727f9dd91ffa0afac489a777a9d49d743))
* **grafana_stack:** deploy the runner guest blocked-process alert from grafana-dashboards v1.45.1 ([#3836](https://github.com/dryvist/ansible-proxmox-apps/issues/3836)) ([f77f04b](https://github.com/dryvist/ansible-proxmox-apps/commit/f77f04b3f8798a8a475995b7fb891c6cb6bd786b))
* **grafana_stack:** deploy the tracker exporter health alert from the pinned release ([#3847](https://github.com/dryvist/ansible-proxmox-apps/issues/3847)) ([746468b](https://github.com/dryvist/ansible-proxmox-apps/commit/746468bfa4948c981a155c54ff7d2c1264dc7131))
* **grafana_stack:** page when OpenHands refuses a webhook delivery ([#4218](https://github.com/dryvist/ansible-proxmox-apps/issues/4218)) ([2c1cf3b](https://github.com/dryvist/ansible-proxmox-apps/commit/2c1cf3b7aeb9a5bffd05013ac3e438c4813994f9))
* **grafana_stack:** provision the Postgres resilience alert rules ([#3944](https://github.com/dryvist/ansible-proxmox-apps/issues/3944)) ([aa5d4e9](https://github.com/dryvist/ansible-proxmox-apps/commit/aa5d4e9fe2cd0281150e3e9fef5dfe4249c9a6d1))
* **grafana_stack:** report 7-day alert state history counts ([#4415](https://github.com/dryvist/ansible-proxmox-apps/issues/4415)) ([7ae0323](https://github.com/dryvist/ansible-proxmox-apps/commit/7ae0323308e5f7ecc0fcc5ebeeb729ceb11f277d))
* **hatchet_docker:** add the work-loop worker (intake, dispatch, audit) ([#4357](https://github.com/dryvist/ansible-proxmox-apps/issues/4357)) ([ef25a54](https://github.com/dryvist/ansible-proxmox-apps/commit/ef25a543c5a31f01f4b0106a6fc705375784cfe4))
* **hatchet_docker:** ask Pepper one small judgment at a time in the work loop ([#4361](https://github.com/dryvist/ansible-proxmox-apps/issues/4361)) ([19475d7](https://github.com/dryvist/ansible-proxmox-apps/commit/19475d7d3016c10c7f9373969c6a619ff630cd3e))
* **inventory:** enable the tracker sql_exporter ([#3822](https://github.com/dryvist/ansible-proxmox-apps/issues/3822)) ([1595eea](https://github.com/dryvist/ansible-proxmox-apps/commit/1595eea522f972413b5fc93b4c1598b32e58e36e))
* **media:** forward extra variables to the media-stack child run ([#4240](https://github.com/dryvist/ansible-proxmox-apps/issues/4240)) ([a15e09d](https://github.com/dryvist/ansible-proxmox-apps/commit/a15e09d8799e03837e2b5ca83fa95f653e36e4de))
* **media:** report the child converge's play timings and failures ([#4269](https://github.com/dryvist/ansible-proxmox-apps/issues/4269)) ([3f3a78a](https://github.com/dryvist/ansible-proxmox-apps/commit/3f3a78a75e9b8a66b7e5052c6b1428cafc7051a9))
* **nautobot:** enable the read-only MCP token publish in inventory ([#3815](https://github.com/dryvist/ansible-proxmox-apps/issues/3815)) ([eb48260](https://github.com/dryvist/ansible-proxmox-apps/commit/eb48260908759fc500ba7e09df6517396814d9e9))
* **ntfy_docker:** add a semaphore message template ([#4311](https://github.com/dryvist/ansible-proxmox-apps/issues/4311)) ([11abc57](https://github.com/dryvist/ansible-proxmox-apps/commit/11abc57da4cd470b8c7998dd01f4c2d60a048188))
* **object_storage:** expire current versions per prefix and the Langfuse event prefix ([#4022](https://github.com/dryvist/ansible-proxmox-apps/issues/4022)) ([c034479](https://github.com/dryvist/ansible-proxmox-apps/commit/c034479c746b6f6cb2eca55bc62ac19d9eeca01f))
* **object_storage:** per-bucket lifecycle opt-out and raw event archive bucket ([#4036](https://github.com/dryvist/ansible-proxmox-apps/issues/4036)) ([c0c076c](https://github.com/dryvist/ansible-proxmox-apps/commit/c0c076cbcb4db96e444007e1c5accbcef025c2fb))
* **object_storage:** prefix-scoped lifecycle rules; expire postgres/ noncurrent versions after 1 day ([#3829](https://github.com/dryvist/ansible-proxmox-apps/issues/3829)) ([5373934](https://github.com/dryvist/ansible-proxmox-apps/commit/5373934496affbfb6ac921e0dbd9cf803ac0b827))
* **object_storage:** take bucket credential paths from the secrets arrangement ([#4382](https://github.com/dryvist/ansible-proxmox-apps/issues/4382)) ([e96c8f9](https://github.com/dryvist/ansible-proxmox-apps/commit/e96c8f97d40955f49958a2ba167c752f82225deb))
* **observability:** 60-second collection baseline for Prometheus and UniFi Telegraf ([#4039](https://github.com/dryvist/ansible-proxmox-apps/issues/4039)) ([ae2c47d](https://github.com/dryvist/ansible-proxmox-apps/commit/ae2c47dfbca95d8fa0a7ba845ee4f5aed751d57b))
* **observability:** 60-second collection baseline for Prometheus and UniFi Telegraf ([#4040](https://github.com/dryvist/ansible-proxmox-apps/issues/4040)) ([9f9c6da](https://github.com/dryvist/ansible-proxmox-apps/commit/9f9c6da55c9e48a9fcdfbdf74d98bc24d68eb9cf))
* **openhands:** count automation runs by status from trace spans ([#4230](https://github.com/dryvist/ansible-proxmox-apps/issues/4230)) ([5d1be0a](https://github.com/dryvist/ansible-proxmox-apps/commit/5d1be0a190be88fa5e9dd3dfadd84594b3185e87))
* **openhands:** enable the Canvas automations on the OpenHands host ([#4064](https://github.com/dryvist/ansible-proxmox-apps/issues/4064)) ([7b6f0d2](https://github.com/dryvist/ansible-proxmox-apps/commit/7b6f0d28e7701ea37f112c2cdfb0ba7b68273ea9))
* **openhands:** give Vikunja task runs a fresh GitHub installation token ([#4212](https://github.com/dryvist/ansible-proxmox-apps/issues/4212)) ([e68ce3b](https://github.com/dryvist/ansible-proxmox-apps/commit/e68ce3bd7af06ba36ae16f15e06469ba80eb7be4))
* **openhands:** load scheduled automations alone and dispatch one on demand ([#4146](https://github.com/dryvist/ansible-proxmox-apps/issues/4146)) ([f5eb067](https://github.com/dryvist/ansible-proxmox-apps/commit/f5eb06719742227e2b703e26817a784166e93adf))
* **openhands:** load scheduled automations with the CI-fix automations ([#4052](https://github.com/dryvist/ansible-proxmox-apps/issues/4052)) ([6485d88](https://github.com/dryvist/ansible-proxmox-apps/commit/6485d88de310f41b186c8e0256f57bd395a86e79))
* **openhands:** report the newest automation run's conversation events ([#4203](https://github.com/dryvist/ansible-proxmox-apps/issues/4203)) ([cc66010](https://github.com/dryvist/ansible-proxmox-apps/commit/cc660100bc2632ce0def2d934bf3e476ccf5d50e))
* **openhands:** report the Vikunja task automation's source, runs and events log on a read-only tag ([#4179](https://github.com/dryvist/ansible-proxmox-apps/issues/4179)) ([ef781df](https://github.com/dryvist/ansible-proxmox-apps/commit/ef781df4867f18d699f180abe88657c1cf270484))
* **openhands:** run the Vikunja task automation on a signed Vikunja webhook ([#4155](https://github.com/dryvist/ansible-proxmox-apps/issues/4155)) ([6a4f4c2](https://github.com/dryvist/ansible-proxmox-apps/commit/6a4f4c2aa77c72a75eab910a0f35d11105bb7191))
* **openhands:** set aside the agent server stores on request and store every value again ([#4260](https://github.com/dryvist/ansible-proxmox-apps/issues/4260)) ([164d37d](https://github.com/dryvist/ansible-proxmox-apps/commit/164d37d83f9668cf0304b5683f0515b2c8aea7db))
* **openhands:** show conversation container output when the automation load fails ([#4148](https://github.com/dryvist/ansible-proxmox-apps/issues/4148)) ([a4963cb](https://github.com/dryvist/ansible-proxmox-apps/commit/a4963cb59fd28bb85245ff49ee313e90774d0b32))
* **openhands:** show turn-delivery lines in the automation status report ([#4228](https://github.com/dryvist/ansible-proxmox-apps/issues/4228)) ([ec0bbb1](https://github.com/dryvist/ansible-proxmox-apps/commit/ec0bbb13e955790579be5ff6a3268e6ed7c6b2d6))
* per-VLAN ingress for keepalived, Traefik local-first and Split Horizon ([#4334](https://github.com/dryvist/ansible-proxmox-apps/issues/4334)) ([18ceabb](https://github.com/dryvist/ansible-proxmox-apps/commit/18ceabbe92e323ee7cdc6f513b41f9b9155555f2))
* **postgres:** read the pgBackRest bucket name from the credential store ([#3759](https://github.com/dryvist/ansible-proxmox-apps/issues/3759)) ([18b60b3](https://github.com/dryvist/ansible-proxmox-apps/commit/18b60b3625c14a5ad25ee256de31804c0c177ac0))
* **postgres:** restart the cluster service on failure and export systemd unit state ([#3939](https://github.com/dryvist/ansible-proxmox-apps/issues/3939)) ([1a98d5c](https://github.com/dryvist/ansible-proxmox-apps/commit/1a98d5c5dbb02406c4cd66b4375eaf5eb7e7a470))
* **postgres:** run the pgBackRest exporter and scrape it ([#3931](https://github.com/dryvist/ansible-proxmox-apps/issues/3931)) ([08b0d7e](https://github.com/dryvist/ansible-proxmox-apps/commit/08b0d7e3f2bd71a33d507d3dd7bf477c30b37511))
* **prometheus_stack:** 60 s collection baseline with per-job exceptions ([#4033](https://github.com/dryvist/ansible-proxmox-apps/issues/4033)) ([c9253eb](https://github.com/dryvist/ansible-proxmox-apps/commit/c9253eb0e6b3cd7acf06a28e78d5aabebdd23dfd))
* **prometheus_stack:** add the tracker sql_exporter and read-only Postgres logins ([#3773](https://github.com/dryvist/ansible-proxmox-apps/issues/3773)) ([367d869](https://github.com/dryvist/ansible-proxmox-apps/commit/367d8694b30164cfe989f28d442d830a2cf3cd41))
* **prometheus_stack:** enable the quota exporter ([#4362](https://github.com/dryvist/ansible-proxmox-apps/issues/4362)) ([f57dfb1](https://github.com/dryvist/ansible-proxmox-apps/commit/f57dfb1c479398fe48e9da246d650e71dd34adac))
* **prometheus_stack:** fetch sql_exporter collectors from their repository ([#3972](https://github.com/dryvist/ansible-proxmox-apps/issues/3972)) ([1799963](https://github.com/dryvist/ansible-proxmox-apps/commit/179996315235758e1d77ac633cfcf14e5af67f3a))
* **prometheus:** keep guest blocked and running process counts ([#3833](https://github.com/dryvist/ansible-proxmox-apps/issues/3833)) ([771aaff](https://github.com/dryvist/ansible-proxmox-apps/commit/771aaff8280656c6c06804f4cf75e8154bd8044f))
* **proxmox_backup_server:** verify each new snapshot when its backup ends ([#3953](https://github.com/dryvist/ansible-proxmox-apps/issues/3953)) ([18c93d8](https://github.com/dryvist/ansible-proxmox-apps/commit/18c93d80c37a67874867dcc896e64f46a96458fc))
* **raw_cache:** cache Node.js release archives ([#4126](https://github.com/dryvist/ansible-proxmox-apps/issues/4126)) ([19012f0](https://github.com/dryvist/ansible-proxmox-apps/commit/19012f092a8dbd5e48047223b605c0a2f1dece2a))
* **roles:** add UniFi Insights role, inventory group, Cribl feed ([#3753](https://github.com/dryvist/ansible-proxmox-apps/issues/3753)) ([444aaae](https://github.com/dryvist/ansible-proxmox-apps/commit/444aaae505f317980e0c97890c46f0dfd95ed647))
* **site:** refuse a tags-only launch that names no tags ([#4184](https://github.com/dryvist/ansible-proxmox-apps/issues/4184)) ([15a7361](https://github.com/dryvist/ansible-proxmox-apps/commit/15a73618ad67f9c2924019671ec563effa454071))
* **status-post:** add a spec-driven status post and the shared status-line renderer ([#3808](https://github.com/dryvist/ansible-proxmox-apps/issues/3808)) ([1d540f5](https://github.com/dryvist/ansible-proxmox-apps/commit/1d540f537d71952771bc9751efcb3899f4521329))
* **status-post:** add the GPU utilization post with per-series rows ([#3819](https://github.com/dryvist/ansible-proxmox-apps/issues/3819)) ([072f916](https://github.com/dryvist/ansible-proxmox-apps/commit/072f916e051f91c9183fa4806f50917432747cc8))
* **status-post:** link status lines to their Grafana dashboard ([#3858](https://github.com/dryvist/ansible-proxmox-apps/issues/3858)) ([0b21562](https://github.com/dryvist/ansible-proxmox-apps/commit/0b21562e266ac41d9370aed3b4c5b9f28d4573f3))
* **status-post:** open pull requests are green at 30 ([#3825](https://github.com/dryvist/ansible-proxmox-apps/issues/3825)) ([b6c71bd](https://github.com/dryvist/ansible-proxmox-apps/commit/b6c71bd32ab34def47b54f8ab5e5f3e5be94364c))
* **status-post:** report GPU utilization over the last hour with busy slots ([#4289](https://github.com/dryvist/ansible-proxmox-apps/issues/4289)) ([5549b86](https://github.com/dryvist/ansible-proxmox-apps/commit/5549b8699016f92c8c347be901acabcaac7ec862))
* **technitium_dns:** forward the parent apex domain to the gateway ([#4339](https://github.com/dryvist/ansible-proxmox-apps/issues/4339)) ([bbaef1a](https://github.com/dryvist/ansible-proxmox-apps/commit/bbaef1acded03470e8a896fedff0f969e2a573d6))
* **technitium_dns:** pin the Split Horizon app zip sha256 ([#4343](https://github.com/dryvist/ansible-proxmox-apps/issues/4343)) ([f6212f0](https://github.com/dryvist/ansible-proxmox-apps/commit/f6212f0602e67912800a588884b7a174472ca96c))
* **technitium_dns:** publish a CNAME for each guest inventory name that differs from its hostname ([#3780](https://github.com/dryvist/ansible-proxmox-apps/issues/3780)) ([df9f98a](https://github.com/dryvist/ansible-proxmox-apps/commit/df9f98a9e1b9ae146b989a0133c3cf9d67ae8f8c))
* **technitium:** add apex-domain conditional forwarder support ([#4335](https://github.com/dryvist/ansible-proxmox-apps/issues/4335)) ([19f690b](https://github.com/dryvist/ansible-proxmox-apps/commit/19f690bf79dfefb6b93e37f61dd2ccc5a5c8869c))
* track ansible-secrets-management at its develop branch ([#3982](https://github.com/dryvist/ansible-proxmox-apps/issues/3982)) ([59b71e2](https://github.com/dryvist/ansible-proxmox-apps/commit/59b71e2c89f8ab79addee88142f79cc2a94832cc))
* **verify-grafana-dashboards:** assert release alert rules are loaded and summarise firing groups ([#3866](https://github.com/dryvist/ansible-proxmox-apps/issues/3866)) ([bf39ed6](https://github.com/dryvist/ansible-proxmox-apps/commit/bf39ed68ed9e301f90b143a9f4b5329f7cb8bf11))
* **vikunja:** add a dedicated vikunja-clerk agent token tier ([#4041](https://github.com/dryvist/ansible-proxmox-apps/issues/4041)) ([3373670](https://github.com/dryvist/ansible-proxmox-apps/commit/3373670ee0ae779ad9555f12397714447875607e))
* **vikunja:** add an opt-in OpenHands events probe ([#4225](https://github.com/dryvist/ansible-proxmox-apps/issues/4225)) ([164f51b](https://github.com/dryvist/ansible-proxmox-apps/commit/164f51bc0d6a75a4ca885404f5e5d35af722541d))
* **vikunja:** add projects read to a token permission set ([#3857](https://github.com/dryvist/ansible-proxmox-apps/issues/3857)) ([b726270](https://github.com/dryvist/ansible-proxmox-apps/commit/b726270a255163419ef49541207463ffe9fd9aba))
* **vikunja:** add the openhands agent role that reads one task and comments on it ([#4205](https://github.com/dryvist/ansible-proxmox-apps/issues/4205)) ([f8f8d06](https://github.com/dryvist/ansible-proxmox-apps/commit/f8f8d0647ead2d9c8126ddbd29dc4f0fad9c1245))
* **vikunja:** declare one bot user per calling role and verify each role's token ([#4058](https://github.com/dryvist/ansible-proxmox-apps/issues/4058)) ([7f58e8b](https://github.com/dryvist/ansible-proxmox-apps/commit/7f58e8b0584fa38b1bffe5718515831d4ba63012))
* **vikunja:** declare signed project webhooks ([#3883](https://github.com/dryvist/ansible-proxmox-apps/issues/3883)) ([72abb88](https://github.com/dryvist/ansible-proxmox-apps/commit/72abb88a873c517e0a7fa2f2ac8103acd16ea359))
* **vikunja:** declare tracker labels and kanban buckets ([#4054](https://github.com/dryvist/ansible-proxmox-apps/issues/4054)) ([85ddd87](https://github.com/dryvist/ansible-proxmox-apps/commit/85ddd87f2f2a6dab9e47b548fb048c05429cf2c4))
* **vikunja:** drop delete actions from the write tier token ([#3762](https://github.com/dryvist/ansible-proxmox-apps/issues/3762)) ([9e23abc](https://github.com/dryvist/ansible-proxmox-apps/commit/9e23abc97b78bcb4e84d2399ff2353d301a3d357))
* **vikunja:** enable the eleven agent roles ([#4079](https://github.com/dryvist/ansible-proxmox-apps/issues/4079)) ([9110cb3](https://github.com/dryvist/ansible-proxmox-apps/commit/9110cb38123e4350c564742984502857e4962e73))
* **vikunja:** exact project shares for the clerk service user through a share-only tier ([#3908](https://github.com/dryvist/ansible-proxmox-apps/issues/3908)) ([4bededc](https://github.com/dryvist/ansible-proxmox-apps/commit/4bededc7be5108751463e0ac671c46a27ecb636b))
* **vikunja:** feed task change events to a capped HTTP source of the stream role ([#4077](https://github.com/dryvist/ansible-proxmox-apps/issues/4077)) ([9f13ca3](https://github.com/dryvist/ansible-proxmox-apps/commit/9f13ca361f5584a9f991dbf0647ee970a4dba243))
* **vikunja:** give every app_logins caller its Vikunja login from the shared registry ([#4331](https://github.com/dryvist/ansible-proxmox-apps/issues/4331)) ([1c403f2](https://github.com/dryvist/ansible-proxmox-apps/commit/1c403f26cba4f8e491f05df749ebb6909b0f50fa))
* **vikunja:** grant the clerk token projects read ([b726270](https://github.com/dryvist/ansible-proxmox-apps/commit/b726270a255163419ef49541207463ffe9fd9aba))
* **vikunja:** let a task webhook row sign with its own secret ([#4156](https://github.com/dryvist/ansible-proxmox-apps/issues/4156)) ([e46ca01](https://github.com/dryvist/ansible-proxmox-apps/commit/e46ca010920234264524a96e3a8090cefce6dd2f))
* **vikunja:** read the task webhook secret from the apps domain ([#3886](https://github.com/dryvist/ansible-proxmox-apps/issues/3886)) ([02b210d](https://github.com/dryvist/ansible-proxmox-apps/commit/02b210d23626218bb42c88b64754d13e08daca8e))
* **vikunja:** report the declared project webhooks and Vikunja's webhook log on a read-only tag ([#4180](https://github.com/dryvist/ansible-proxmox-apps/issues/4180)) ([1365c88](https://github.com/dryvist/ansible-proxmox-apps/commit/1365c88124b4d4d9ae7e88a937f14d16baa44863))
* **vikunja:** send OpenHands trigger project task events to the OpenHands event source ([#4168](https://github.com/dryvist/ansible-proxmox-apps/issues/4168)) ([9faa457](https://github.com/dryvist/ansible-proxmox-apps/commit/9faa457828d5a82d3715bffd632f07fa08552dc5))
* **vikunja:** share each role's projects with its bot by a per-project right map ([#4073](https://github.com/dryvist/ansible-proxmox-apps/issues/4073)) ([657366c](https://github.com/dryvist/ansible-proxmox-apps/commit/657366c3c7c212437a055bd0933f34cea299e435))
* **youtrack:** publish the agent tier value from the YouTrack play ([#4060](https://github.com/dryvist/ansible-proxmox-apps/issues/4060)) ([d955510](https://github.com/dryvist/ansible-proxmox-apps/commit/d955510db110dff1a8a10a92b08ed790acd05f81))
* **youtrack:** publish the agent-tier token to the secret store ([#4016](https://github.com/dryvist/ansible-proxmox-apps/issues/4016)) ([1f9fc98](https://github.com/dryvist/ansible-proxmox-apps/commit/1f9fc98c9165d246492a045f5202da178bca6e48))
* **zammad:** declare an Acceptance group for evaluation runs ([#4098](https://github.com/dryvist/ansible-proxmox-apps/issues/4098)) ([7770fd3](https://github.com/dryvist/ansible-proxmox-apps/commit/7770fd32956cbfc633bc4be9472a80c9a9099f80))
* **zammad:** gate the app-agent token publish separately and enable it ([bc2a96d](https://github.com/dryvist/ansible-proxmox-apps/commit/bc2a96d0cdbed8aa61aed00519f302531971e163))
* **zammad:** publish the clerk token to its own agent tier leaf ([#4159](https://github.com/dryvist/ansible-proxmox-apps/issues/4159)) ([85a0fea](https://github.com/dryvist/ansible-proxmox-apps/commit/85a0feaaabe6c0bbea792cceaa5c890d91cd1d7e))
* **zammad:** zammad-triage and zammad-clerk service users and tokens ([#3932](https://github.com/dryvist/ansible-proxmox-apps/issues/3932)) ([8853996](https://github.com/dryvist/ansible-proxmox-apps/commit/8853996fde4929ae7906bc884770d1efbabbf3d1))


### Bug Fixes

* **agent_sandbox:** keep a job with a published PR succeeded when the bundle export fails ([#3947](https://github.com/dryvist/ansible-proxmox-apps/issues/3947)) ([91f2c61](https://github.com/dryvist/ansible-proxmox-apps/commit/91f2c6145d60f3873eb392cdb7f4ab337e623d5b))
* **agent_sandbox:** pin the sandbox image to the current build ([#3956](https://github.com/dryvist/ansible-proxmox-apps/issues/3956)) ([91a19fd](https://github.com/dryvist/ansible-proxmox-apps/commit/91a19fdb17b69dd45ea55c5146c995d073a78543))
* **apt:** never send apt to the open web when no cache answers ([#4125](https://github.com/dryvist/ansible-proxmox-apps/issues/4125)) ([cca11d9](https://github.com/dryvist/ansible-proxmox-apps/commit/cca11d9e8fc64a845d3828e8f34e92844c95d038))
* **ci:** align the AI Merge Gate caller with the canonical caller ([#3960](https://github.com/dryvist/ansible-proxmox-apps/issues/3960)) ([363d3a2](https://github.com/dryvist/ansible-proxmox-apps/commit/363d3a25efb6d777baada13ca3f2dac4f75f4945))
* **ci:** follow the v2 line for the CI fix workflow ([#3973](https://github.com/dryvist/ansible-proxmox-apps/issues/3973)) ([c0cd9bd](https://github.com/dryvist/ansible-proxmox-apps/commit/c0cd9bd0548aa06fe2afb88fcf3b9079fa47fde7))
* **ci:** grant the AI Merge Gate caller the permissions its reusable workflow requests ([363d3a2](https://github.com/dryvist/ansible-proxmox-apps/commit/363d3a25efb6d777baada13ca3f2dac4f75f4945))
* **ci:** run the AI merge gate on the canonical pull request event types ([#3969](https://github.com/dryvist/ansible-proxmox-apps/issues/3969)) ([3d4c997](https://github.com/dryvist/ansible-proxmox-apps/commit/3d4c9971f325970743365d726574cd6b813e7464))
* **cribl_stream:** attribute each Hermes cron run outcome to its profile ([#4027](https://github.com/dryvist/ansible-proxmox-apps/issues/4027)) ([251ed86](https://github.com/dryvist/ansible-proxmox-apps/commit/251ed863a429a51c0bda9d3955e04fca6a918452))
* **cribl_stream:** count every failed Hermes cron run as a failed outcome ([#4024](https://github.com/dryvist/ansible-proxmox-apps/issues/4024)) ([30e813f](https://github.com/dryvist/ansible-proxmox-apps/commit/30e813fc2203689511a6c0d475008e51b08e77fc))
* **cribl_stream:** deploy GitHub Actions collection jobs in jobs.yml ([#4325](https://github.com/dryvist/ansible-proxmox-apps/issues/4325)) ([b06c13d](https://github.com/dryvist/ansible-proxmox-apps/commit/b06c13d1580e34aed435553be23c4c979fea1dbe))
* **cribl_stream:** match OTEL drop prefixes without an arrow function ([#3818](https://github.com/dryvist/ansible-proxmox-apps/issues/3818)) ([6e783ff](https://github.com/dryvist/ansible-proxmox-apps/commit/6e783ffa0bc3297a3555a665008634282f3c6fac))
* **cribl_stream:** pass only consumed events into the macOS fan-out pack ([#4368](https://github.com/dryvist/ansible-proxmox-apps/issues/4368)) ([8ef1850](https://github.com/dryvist/ansible-proxmox-apps/commit/8ef1850f54bbb2935a8db892996abe9526c9ab62))
* **cribl_stream:** publish one Hermes cron outcome per run with its profile ([#3897](https://github.com/dryvist/ansible-proxmox-apps/issues/3897)) ([7ce9d83](https://github.com/dryvist/ansible-proxmox-apps/commit/7ce9d83dda12b529385cbbde61229783b193c226))
* **cribl_stream:** read the Langfuse key pair from the Langfuse service leaf's generated field names ([#4379](https://github.com/dryvist/ansible-proxmox-apps/issues/4379)) ([fdd9974](https://github.com/dryvist/ansible-proxmox-apps/commit/fdd9974ce643f871aee20684a7826659fb17fd14))
* **cribl_stream:** replace encrypted reasoning blobs with a marker on the ai_stamp Splunk leg ([#4373](https://github.com/dryvist/ansible-proxmox-apps/issues/4373)) ([1d75a09](https://github.com/dryvist/ansible-proxmox-apps/commit/1d75a09a6cb57b58a804ef281b135cb991340526))
* **cribl_stream:** sample the MLX pack leg to Splunk to one Edge poll per minute ([#4019](https://github.com/dryvist/ansible-proxmox-apps/issues/4019)) ([6c758c6](https://github.com/dryvist/ansible-proxmox-apps/commit/6c758c6b1d29a99dad433bf26b0982883cb6b97d))
* **cribl_stream:** sample the raw mlx:metrics Splunk copy to one memory event per minute ([#4017](https://github.com/dryvist/ansible-proxmox-apps/issues/4017)) ([f756a76](https://github.com/dryvist/ansible-proxmox-apps/commit/f756a766754a90cdb869118cb10b0971bb9fb0fb))
* **cribl_stream:** sample traefik 2xx/3xx access lines to 1 in 10 on the Splunk leg ([#4018](https://github.com/dryvist/ansible-proxmox-apps/issues/4018)) ([9b87f19](https://github.com/dryvist/ansible-proxmox-apps/commit/9b87f197ddc2655922aa145a24c1ed8dedd44c42))
* **cribl_stream:** send Splunk only the metric names its searches read ([#4013](https://github.com/dryvist/ansible-proxmox-apps/issues/4013)) ([d510804](https://github.com/dryvist/ansible-proxmox-apps/commit/d51080403424d41eef274cdf77e7da34defae0e2))
* **cribl_stream:** send Splunk only the node_exporter series it searches ([#4012](https://github.com/dryvist/ansible-proxmox-apps/issues/4012)) ([ea8f42d](https://github.com/dryvist/ansible-proxmox-apps/commit/ea8f42d81ca5ed77b27ec89b09523151222e5927))
* **cribl_stream:** test the metric name in _metric on the Splunk metrics leg ([#4015](https://github.com/dryvist/ansible-proxmox-apps/issues/4015)) ([3aacecd](https://github.com/dryvist/ansible-proxmox-apps/commit/3aacecdb9c5a9abcc25a4ea289dfc2be1a3a34dd))
* **cribl_stream:** thin the raw MLX, UniFi and span legs to Splunk ([#4014](https://github.com/dryvist/ansible-proxmox-apps/issues/4014)) ([6e250be](https://github.com/dryvist/ansible-proxmox-apps/commit/6e250be4e520d0a18a87832b58619edac886a3dd))
* **cribl:** make Suppress key expressions JavaScript template literals ([#3799](https://github.com/dryvist/ansible-proxmox-apps/issues/3799)) ([c10567d](https://github.com/dryvist/ansible-proxmox-apps/commit/c10567d58ddb979b0d0e679e57ebc0638ff45629))
* **cribl:** publish the Hermes cron run counter ([#3785](https://github.com/dryvist/ansible-proxmox-apps/issues/3785)) ([5f867dd](https://github.com/dryvist/ansible-proxmox-apps/commit/5f867dd61e37be3219792e75be32c787503cbeae))
* **cribl:** replace nullish operators in OTEL pipeline expressions ([#3803](https://github.com/dryvist/ansible-proxmox-apps/issues/3803)) ([9a082b2](https://github.com/dryvist/ansible-proxmox-apps/commit/9a082b2a0830248ece9b06f9a684ab2f8f4b1bcf))
* **cribl:** use the publish_metrics fields schema in metric pipelines ([#3795](https://github.com/dryvist/ansible-proxmox-apps/issues/3795)) ([9619132](https://github.com/dryvist/ansible-proxmox-apps/commit/9619132e8daa2497a69e4ed58a6da0e2623e0aa0))
* **deps:** update dependency jpe-ansible/homelab-contracts to v5.85.3 ([#4274](https://github.com/dryvist/ansible-proxmox-apps/issues/4274)) ([9b67d6f](https://github.com/dryvist/ansible-proxmox-apps/commit/9b67d6fdc01794277042e6f5de76f5eaaab16f2b))
* **deps:** update jpe-ansible/homelab-contracts to v5.79.2 ([#4037](https://github.com/dryvist/ansible-proxmox-apps/issues/4037)) ([610ffdd](https://github.com/dryvist/ansible-proxmox-apps/commit/610ffdd778e6511f3c8edc7a9928de5d4555b185))
* **github_runner_arc:** ensure k3s has FQDN facts ([#4405](https://github.com/dryvist/ansible-proxmox-apps/issues/4405)) ([778591b](https://github.com/dryvist/ansible-proxmox-apps/commit/778591bebb52b00131ffd38b77d220bb0b809347))
* **github_runner_arc:** gather the facts the k3s role reads ([#4372](https://github.com/dryvist/ansible-proxmox-apps/issues/4372)) ([def00a4](https://github.com/dryvist/ansible-proxmox-apps/commit/def00a4adabbb8132aca36e80fa476b5dfaa8077))
* **github_runner_arc:** state the memory bound as requests, not limits ([#4306](https://github.com/dryvist/ansible-proxmox-apps/issues/4306)) ([efbfd8f](https://github.com/dryvist/ansible-proxmox-apps/commit/efbfd8fc72e2e5290199d1bae29b7405a2139407))
* **github_runner_arc:** use upstream single-node k3s setup ([#4383](https://github.com/dryvist/ansible-proxmox-apps/issues/4383)) ([187d724](https://github.com/dryvist/ansible-proxmox-apps/commit/187d724bce3d2671d4ddf4b7517abd7fdbb51a74))
* **github_runner:** expose runner defaults to the ARC scale sets ([#4358](https://github.com/dryvist/ansible-proxmox-apps/issues/4358)) ([8693c58](https://github.com/dryvist/ansible-proxmox-apps/commit/8693c581f8624100b4bb491640354806fd087ffe))
* **github_runner:** format the host memory expression for the Jinja spacing rule ([#4346](https://github.com/dryvist/ansible-proxmox-apps/issues/4346)) ([22959a1](https://github.com/dryvist/ansible-proxmox-apps/commit/22959a17fa961463a09db74f0bc82092c58cd3ac))
* **github_runner:** grow the Docker data filesystem onto an enlarged disk ([#3921](https://github.com/dryvist/ansible-proxmox-apps/issues/3921)) ([e202cde](https://github.com/dryvist/ansible-proxmox-apps/commit/e202cdef13456ff7d4ad0f68f9de9af1bfb98e33))
* **github_runner:** judge only installed runner units in check mode ([#3838](https://github.com/dryvist/ansible-proxmox-apps/issues/3838)) ([77f05a0](https://github.com/dryvist/ansible-proxmox-apps/commit/77f05a09c4e2607f64691afdb7ad5a051d01af46))
* **github_runner:** mount nothing from the host on review slots ([#3909](https://github.com/dryvist/ansible-proxmox-apps/issues/3909)) ([6fbe2a9](https://github.com/dryvist/ansible-proxmox-apps/commit/6fbe2a93597d13648514f4e3d42f16dc445dbde5))
* **github_runner:** poll the data filesystem format past the task timeout ([#3936](https://github.com/dryvist/ansible-proxmox-apps/issues/3936)) ([9ad56c3](https://github.com/dryvist/ansible-proxmox-apps/commit/9ad56c333f5689dec55f1298b45512831503e617))
* **github_runner:** register review slots with only their own labels ([#3914](https://github.com/dryvist/ansible-proxmox-apps/issues/3914)) ([327e815](https://github.com/dryvist/ansible-proxmox-apps/commit/327e815b8041d302d9c7def3daf8e6dde1392d38))
* **github_runner:** report every container audit finding before asserting ([#3924](https://github.com/dryvist/ansible-proxmox-apps/issues/3924)) ([20e533a](https://github.com/dryvist/ansible-proxmox-apps/commit/20e533a7b30f6e9b5c12774b1f6fae5d0e2b6f42))
* **github_runner:** size docker-host pools to fit the pool-limit gate ([#3837](https://github.com/dryvist/ansible-proxmox-apps/issues/3837)) ([457be93](https://github.com/dryvist/ansible-proxmox-apps/commit/457be93eb33147af79dda887f1211c5a0774b6e7))
* **github-runner-arc:** run the scale sets under the runner converge tag ([#4352](https://github.com/dryvist/ansible-proxmox-apps/issues/4352)) ([8a2b145](https://github.com/dryvist/ansible-proxmox-apps/commit/8a2b145c5de6c66004e8470015030e11caccf179))
* **github-runner:** fit fifteen slots on the second CI guest inside the capacity gate ([#4302](https://github.com/dryvist/ansible-proxmox-apps/issues/4302)) ([0d1e9a8](https://github.com/dryvist/ansible-proxmox-apps/commit/0d1e9a8ffefb2aa40921cc592d5ea9c68da06814))
* **github-runner:** fit the second CI guest pools inside the capacity gate ([#3835](https://github.com/dryvist/ansible-proxmox-apps/issues/3835)) ([349a0de](https://github.com/dryvist/ansible-proxmox-apps/commit/349a0de07f99889630458e3b3d84791d692f3f79))
* **github-runner:** fit the second CI guest's pools inside the capacity gate ([349a0de](https://github.com/dryvist/ansible-proxmox-apps/commit/349a0de07f99889630458e3b3d84791d692f3f79))
* **github-runner:** keep the enterprise name key from the env document ([#4315](https://github.com/dryvist/ansible-proxmox-apps/issues/4315)) ([8d3e80c](https://github.com/dryvist/ansible-proxmox-apps/commit/8d3e80c8ed7ce80489b6c3e91a9e27f660bf9020))
* **github-runner:** size the capacity gate from the declared guest memory ([#4303](https://github.com/dryvist/ansible-proxmox-apps/issues/4303)) ([5284d1f](https://github.com/dryvist/ansible-proxmox-apps/commit/5284d1fb8c316c6ec00d958647b52385f4b69862))
* **glance:** pin the published v0.8.8 release checksum ([#3986](https://github.com/dryvist/ansible-proxmox-apps/issues/3986)) ([16d897e](https://github.com/dryvist/ansible-proxmox-apps/commit/16d897e2b67d126dcd7e8c7bb4a8324065557d3b))
* **grafana_stack:** alert on GPU engine, DCGM and node exporter jobs with a 15m target-down rule ([#4385](https://github.com/dryvist/ansible-proxmox-apps/issues/4385)) ([a613676](https://github.com/dryvist/ansible-proxmox-apps/commit/a6136765fbe2108201270ad33a067c812978f1fe))
* **grafana_stack:** fetch dashboards at floating v1 ([#4327](https://github.com/dryvist/ansible-proxmox-apps/issues/4327)) ([e31484c](https://github.com/dryvist/ansible-proxmox-apps/commit/e31484cd21efa9d97fd7919c3fd01966f25ee486))
* **grafana_stack:** fire probe-down and target-down rules for a series that reports 0 ([#4408](https://github.com/dryvist/ansible-proxmox-apps/issues/4408)) ([0fb08ba](https://github.com/dryvist/ansible-proxmox-apps/commit/0fb08bad6dd24e416dd2dc266d95e3cc1e70c6df))
* **grafana_stack:** pin grafana-dashboards v1.47.1 ([#3854](https://github.com/dryvist/ansible-proxmox-apps/issues/3854)) ([d7144f7](https://github.com/dryvist/ansible-proxmox-apps/commit/d7144f77a23c32a858e029cae1b594bd50b0d9ab))
* **grafana_stack:** pin grafana-dashboards v1.52.1 ([#4232](https://github.com/dryvist/ansible-proxmox-apps/issues/4232)) ([dc28625](https://github.com/dryvist/ansible-proxmox-apps/commit/dc286254a16f2f319d55c6fc113eaeeeb82b937d))
* **grafana_stack:** pin grafana-dashboards v1.52.2 ([#4233](https://github.com/dryvist/ansible-proxmox-apps/issues/4233)) ([1655122](https://github.com/dryvist/ansible-proxmox-apps/commit/1655122a66793b787acbcfe1308fda14d12a4b93))
* **grafana_stack:** poll the stack restart instead of blocking past task_timeout ([#4032](https://github.com/dryvist/ansible-proxmox-apps/issues/4032)) ([27bf909](https://github.com/dryvist/ansible-proxmox-apps/commit/27bf909751b772e7e0c93873a117e05c4bb5b209))
* **grafana:** evaluate Hermes alert rules against VictoriaMetrics ([#4276](https://github.com/dryvist/ansible-proxmox-apps/issues/4276)) ([03e94d3](https://github.com/dryvist/ansible-proxmox-apps/commit/03e94d3d1b3d25678cd90b56a020ae2bccc52bd2))
* **grafana:** leave quota-bound replica mounts out of the disk-usage rules ([#4020](https://github.com/dryvist/ansible-proxmox-apps/issues/4020)) ([2dd3ca7](https://github.com/dryvist/ansible-proxmox-apps/commit/2dd3ca70bd20354c3e637f51302405398d14da92))
* **grafana:** route critical alerts to their channel and bound repeats per issue ([#4005](https://github.com/dryvist/ansible-proxmox-apps/issues/4005)) ([b4b3c44](https://github.com/dryvist/ansible-proxmox-apps/commit/b4b3c445c858a51bdc54269e732a5f11ba19b016))
* **grafana:** stop critical alert flapping and duplicate Hermes pages ([#4279](https://github.com/dryvist/ansible-proxmox-apps/issues/4279)) ([6eaa145](https://github.com/dryvist/ansible-proxmox-apps/commit/6eaa14582c3f4236fb540b87128a91bb8e4a2ab5))
* **inventory:** enable the Nautobot inventory plugin in ansible.cfg ([#4030](https://github.com/dryvist/ansible-proxmox-apps/issues/4030)) ([d72c3f0](https://github.com/dryvist/ansible-proxmox-apps/commit/d72c3f0de7b0093385876c0d0cb05a94dc82094e))
* **inventory:** keep the classify guest out of the GPU engine scrape ([#3790](https://github.com/dryvist/ansible-proxmox-apps/issues/3790)) ([9552f49](https://github.com/dryvist/ansible-proxmox-apps/commit/9552f49861805acc446d5b7d88da073033c4a2e1))
* **molecule:** sign postgres_patroni test certificates one node at a time ([#3782](https://github.com/dryvist/ansible-proxmox-apps/issues/3782)) ([aae6478](https://github.com/dryvist/ansible-proxmox-apps/commit/aae6478c02d7cc92d6426ccd623ab4b44e8e0808))
* **nautobot:** let the MCP token publish run in check mode ([#3824](https://github.com/dryvist/ansible-proxmox-apps/issues/3824)) ([8c7aef6](https://github.com/dryvist/ansible-proxmox-apps/commit/8c7aef6dcf289b0efe0903caf93bc4077c170279))
* **node:** fetch the pinned Node.js runtimes through the raw cache ([#4131](https://github.com/dryvist/ansible-proxmox-apps/issues/4131)) ([9e980ec](https://github.com/dryvist/ansible-proxmox-apps/commit/9e980ecedf75db6a1168e8dbd349022de0a9bdc2))
* **ntfy:** cap Slack fan-out posts at 800 characters ([#4278](https://github.com/dryvist/ansible-proxmox-apps/issues/4278)) ([366bdef](https://github.com/dryvist/ansible-proxmox-apps/commit/366bdef2248cfa0562c5cf74e4f9f9e2b12cd481))
* **object_storage:** let the store's own play run when the published inventory cannot be fetched ([#4028](https://github.com/dryvist/ansible-proxmox-apps/issues/4028)) ([d61095b](https://github.com/dryvist/ansible-proxmox-apps/commit/d61095bf1d640b5f0efc4a9966ffd7162a9b6db8))
* **object_storage:** show a sanitised error when bucket setup fails ([#4407](https://github.com/dryvist/ansible-proxmox-apps/issues/4407)) ([d70cbee](https://github.com/dryvist/ansible-proxmox-apps/commit/d70cbeee796abecf953969f9ad2658a0f40de8f4))
* **openbao:** keep the enterprise id and Hermes author repo keys in the platform env doc ([#3802](https://github.com/dryvist/ansible-proxmox-apps/issues/3802)) ([aec9c4c](https://github.com/dryvist/ansible-proxmox-apps/commit/aec9c4ce1a4dd14ada2497b8c84b043951c48fd6))
* **openbao:** keep the workflow-dispatch settings in the platform env prefetch ([#3965](https://github.com/dryvist/ansible-proxmox-apps/issues/3965)) ([6d03ed9](https://github.com/dryvist/ansible-proxmox-apps/commit/6d03ed9abafdd6f0c5328fa30b841359090985f6))
* **openhands:** default the Canvas model to the medium capability ([#4051](https://github.com/dryvist/ansible-proxmox-apps/issues/4051)) ([d882af3](https://github.com/dryvist/ansible-proxmox-apps/commit/d882af3d08fab8b96c6acbe25006610c9a16c56a))
* **openhands:** delete retired agent profiles on each converge ([#4256](https://github.com/dryvist/ansible-proxmox-apps/issues/4256)) ([3d010e6](https://github.com/dryvist/ansible-proxmox-apps/commit/3d010e676669733d6c331157749fd8a4d7aa0102))
* **openhands:** drop ingress retries from the failed-load journal ([#4130](https://github.com/dryvist/ansible-proxmox-apps/issues/4130)) ([8f7acc9](https://github.com/dryvist/ansible-proxmox-apps/commit/8f7acc9be4e2190dd8eb1c1879f5ae59e41e3e1b))
* **openhands:** give the services install a longer uv HTTP timeout ([#4110](https://github.com/dryvist/ansible-proxmox-apps/issues/4110)) ([0518efe](https://github.com/dryvist/ansible-proxmox-apps/commit/0518efe3e0aff43387ee227cdca242945c43b8c7))
* **openhands:** hand Vikunja task runs the router key for the clerk instead of tracker and GitHub tokens ([#4204](https://github.com/dryvist/ansible-proxmox-apps/issues/4204)) ([90729bb](https://github.com/dryvist/ansible-proxmox-apps/commit/90729bb5cd3c5f1a9ceaf9e0375cd2f6e89af85b))
* **openhands:** hide the dispatch assert item, probe name resolution ([#4149](https://github.com/dryvist/ansible-proxmox-apps/issues/4149)) ([85c1428](https://github.com/dryvist/ansible-proxmox-apps/commit/85c1428b2d40687d15588438d6a1f921ec7ffeb9))
* **openhands:** hold cryptography below 51 for the OpenHands services ([#4281](https://github.com/dryvist/ansible-proxmox-apps/issues/4281)) ([422ee3a](https://github.com/dryvist/ansible-proxmox-apps/commit/422ee3ae44784530d9fcd6918f0c754115d0eb8f))
* **openhands:** install through the PyPI cache simple index path ([#4074](https://github.com/dryvist/ansible-proxmox-apps/issues/4074)) ([e0c17d8](https://github.com/dryvist/ansible-proxmox-apps/commit/e0c17d8fd544274796294a28e647d4e6e0aab4d7))
* **openhands:** install through the PyPI cache's simple index path ([e0c17d8](https://github.com/dryvist/ansible-proxmox-apps/commit/e0c17d8fd544274796294a28e647d4e6e0aab4d7))
* **openhands:** keep the Vikunja task automation timeout within the 1800 s cap ([#4174](https://github.com/dryvist/ansible-proxmox-apps/issues/4174)) ([61841ea](https://github.com/dryvist/ansible-proxmox-apps/commit/61841eaf288456b5da75da91a09b39c59666235f))
* **openhands:** let the service user reach its home on the Docker data disk ([#4114](https://github.com/dryvist/ansible-proxmox-apps/issues/4114)) ([3cc8e62](https://github.com/dryvist/ansible-proxmox-apps/commit/3cc8e621f046555e1da979a5a0faaddcb449ed04))
* **openhands:** move to the Agent Canvas 1.46.0 release set ([#4122](https://github.com/dryvist/ansible-proxmox-apps/issues/4122)) ([9572bbc](https://github.com/dryvist/ansible-proxmox-apps/commit/9572bbc0d663c7c3885e3f78979a38e7ee35eefa))
* **openhands:** never replace a launcher secret key already on disk ([#4259](https://github.com/dryvist/ansible-proxmox-apps/issues/4259)) ([1e283d3](https://github.com/dryvist/ansible-proxmox-apps/commit/1e283d3225e0434c1a1541a9f5b077c06c616f9b))
* **openhands:** read automation prompts from ai-llm-prompts v1.159.7 ([#4216](https://github.com/dryvist/ansible-proxmox-apps/issues/4216)) ([bb9326b](https://github.com/dryvist/ansible-proxmox-apps/commit/bb9326bb14dabf87db93ff99416723239188adf0))
* **openhands:** read the event source list from the webhooks field ([#4172](https://github.com/dryvist/ansible-proxmox-apps/issues/4172)) ([93e4ae3](https://github.com/dryvist/ansible-proxmox-apps/commit/93e4ae364b91ee6742c6737efc7736d234adbafe))
* **openhands:** read the prompt catalog through the raw cache ([#4127](https://github.com/dryvist/ansible-proxmox-apps/issues/4127)) ([15aa088](https://github.com/dryvist/ansible-proxmox-apps/commit/15aa08838d9536b40723692ee0c0bb28801c7aca))
* **openhands:** restart the launcher once when its agent server never comes up ([#4132](https://github.com/dryvist/ansible-proxmox-apps/issues/4132)) ([51a1efa](https://github.com/dryvist/ansible-proxmox-apps/commit/51a1efa0623e7dd6663ee92a083fbdbbb04a5104))
* **openhands:** retry the status report's first API call after a restart ([#4254](https://github.com/dryvist/ansible-proxmox-apps/issues/4254)) ([57e54b4](https://github.com/dryvist/ansible-proxmox-apps/commit/57e54b4e1eb6f41cdf549017434cfdd18ee47868))
* **openhands:** run the launcher uvx services from the PyPI and Python caches ([#4121](https://github.com/dryvist/ansible-proxmox-apps/issues/4121)) ([e86bd80](https://github.com/dryvist/ansible-proxmox-apps/commit/e86bd8022817782dbafe4990228ac2601f4ee620))
* **openhands:** run the launcher's uvx services from the PyPI and Python caches ([e86bd80](https://github.com/dryvist/ansible-proxmox-apps/commit/e86bd8022817782dbafe4990228ac2601f4ee620))
* **openhands:** send conversation containers through the sandbox proxy ([#4151](https://github.com/dryvist/ansible-proxmox-apps/issues/4151)) ([045409d](https://github.com/dryvist/ansible-proxmox-apps/commit/045409de4020532491feb59726bb63bcb5274f1c))
* **openhands:** send the event source signing secret only when creating it ([#4175](https://github.com/dryvist/ansible-proxmox-apps/issues/4175)) ([b8411df](https://github.com/dryvist/ansible-proxmox-apps/commit/b8411df7b289552c40bc23b9ab00d11870986519))
* **openhands:** short resolver timeout for conversation containers ([#4150](https://github.com/dryvist/ansible-proxmox-apps/issues/4150)) ([8983ebb](https://github.com/dryvist/ansible-proxmox-apps/commit/8983ebb0c877cf0ded4180f0704b4e8f42555d3c))
* **openhands:** show stored secret names and key agent journal in automation status ([#4214](https://github.com/dryvist/ansible-proxmox-apps/issues/4214)) ([9d75a17](https://github.com/dryvist/ansible-proxmox-apps/commit/9d75a17d3f1c80d35f2e8f81e3c0a60dbc28046f))
* **openhands:** show the launcher journal when the agent server stays down after its restart ([#4138](https://github.com/dryvist/ansible-proxmox-apps/issues/4138)) ([58a067f](https://github.com/dryvist/ansible-proxmox-apps/commit/58a067f89f5aa88f3aa59907c062388e54db399a))
* **openhands:** show the launcher journal when the automation load fails ([#4119](https://github.com/dryvist/ansible-proxmox-apps/issues/4119)) ([8a5486e](https://github.com/dryvist/ansible-proxmox-apps/commit/8a5486ed52f6c42896cb87a188596fcb520d57ae))
* **openhands:** show the launcher's journal when the automation load fails ([8a5486e](https://github.com/dryvist/ansible-proxmox-apps/commit/8a5486ed52f6c42896cb87a188596fcb520d57ae))
* **openhands:** show the newest run's last conversation events in automation status ([#4215](https://github.com/dryvist/ansible-proxmox-apps/issues/4215)) ([54d5211](https://github.com/dryvist/ansible-proxmox-apps/commit/54d5211155572e5dcde77ea3f7e2802eda701686))
* **openhands:** trust the PyPI cache host when installing uv ([#4068](https://github.com/dryvist/ansible-proxmox-apps/issues/4068)) ([ec6ba15](https://github.com/dryvist/ansible-proxmox-apps/commit/ec6ba1544c4c41f7d8db064b9e1a95e5c3cbb15f))
* **openhands:** turn off Agent Canvas product telemetry ([#4255](https://github.com/dryvist/ansible-proxmox-apps/issues/4255)) ([7155d2b](https://github.com/dryvist/ansible-proxmox-apps/commit/7155d2b60843bd78c269bf6c749fd4f4c704e100))
* **openhands:** wait for the agent server before listing profiles ([#4117](https://github.com/dryvist/ansible-proxmox-apps/issues/4117)) ([72e154d](https://github.com/dryvist/ansible-proxmox-apps/commit/72e154d354b491086429342a5825ed9c65b4a683))
* **openhands:** wait longer for the launcher and show its journal on failure ([#4111](https://github.com/dryvist/ansible-proxmox-apps/issues/4111)) ([2334e1e](https://github.com/dryvist/ansible-proxmox-apps/commit/2334e1e6735c7b3cb0777f680dc5cb9716c7a0c7))
* **package-caches:** gather facts explicitly before the cache roles ([#4135](https://github.com/dryvist/ansible-proxmox-apps/issues/4135)) ([348070a](https://github.com/dryvist/ansible-proxmox-apps/commit/348070a588c5fc08d18800b84137c7ca90e19890))
* point homelab-contracts references at jpe-ansible ([#4262](https://github.com/dryvist/ansible-proxmox-apps/issues/4262)) ([e2a85e3](https://github.com/dryvist/ansible-proxmox-apps/commit/e2a85e335ead1a998a61e02ac359dd1b76cbd5fc))
* **postgres:** accept a complete pgBackRest credential record ([#3786](https://github.com/dryvist/ansible-proxmox-apps/issues/3786)) ([c67c974](https://github.com/dryvist/ansible-proxmox-apps/commit/c67c97483a1f38ff34982a1fa36726a03c2f6c55))
* **postgres:** fail the converge when the pgBackRest credential is unreadable ([#3766](https://github.com/dryvist/ansible-proxmox-apps/issues/3766)) ([dad5ad9](https://github.com/dryvist/ansible-proxmox-apps/commit/dad5ad934e2bce7262e72691beef155b388cf298))
* **postgres:** start the initial full pgBackRest backup detached under its systemd unit ([#3807](https://github.com/dryvist/ansible-proxmox-apps/issues/3807)) ([55dbc44](https://github.com/dryvist/ansible-proxmox-apps/commit/55dbc44ab9c3256393e1b8b88ef37bccd0581694))
* **prometheus_stack:** give slow media scrapes 55 seconds ([#4299](https://github.com/dryvist/ansible-proxmox-apps/issues/4299)) ([b437914](https://github.com/dryvist/ansible-proxmox-apps/commit/b43791413e1911d7711eb7d1a6583ad50a64307f))
* **raw_cache:** pin nginx 1.30.8, the current stable release ([#4141](https://github.com/dryvist/ansible-proxmox-apps/issues/4141)) ([78e2895](https://github.com/dryvist/ansible-proxmox-apps/commit/78e2895051afc376dfa8980c81c53abeb77b610f))
* reach Splunk Web and the management API through the TLS proxy ([#4038](https://github.com/dryvist/ansible-proxmox-apps/issues/4038)) ([6273d0b](https://github.com/dryvist/ansible-proxmox-apps/commit/6273d0bdfe7fb7c9fab220803a4a8cc4b3804d3a))
* **run-ansible:** resolve the contracts release over git instead of the GitHub API ([#4169](https://github.com/dryvist/ansible-proxmox-apps/issues/4169)) ([1a32921](https://github.com/dryvist/ansible-proxmox-apps/commit/1a32921914f66f848786846924d71dfe80b3ccc4))
* **service_deadman:** auto-create off-site healthchecks checks on first ping ([cd1416a](https://github.com/dryvist/ansible-proxmox-apps/commit/cd1416a899cb643cf871f9baca05b69c3537fb9f))
* **service_deadman:** create the off-site check on its first ping ([#3800](https://github.com/dryvist/ansible-proxmox-apps/issues/3800)) ([cd1416a](https://github.com/dryvist/ansible-proxmox-apps/commit/cd1416a899cb643cf871f9baca05b69c3537fb9f))
* **site:** keep OPENBAO_GITHUB_PR_RECONCILE_CALLER_OWNERS from the env document ([#3899](https://github.com/dryvist/ansible-proxmox-apps/issues/3899)) ([b9c08af](https://github.com/dryvist/ansible-proxmox-apps/commit/b9c08afa6638020e916f589e1a15c257e457bfa1))
* **site:** keep the PR reconcile inputs from the env document ([#3793](https://github.com/dryvist/ansible-proxmox-apps/issues/3793)) ([482950a](https://github.com/dryvist/ansible-proxmox-apps/commit/482950ad3e00e2198a51b5d0d471f113a7e97393))
* **site:** publish the workstation connection profile only from its dedicated playbook ([#3950](https://github.com/dryvist/ansible-proxmox-apps/issues/3950)) ([f2248f5](https://github.com/dryvist/ansible-proxmox-apps/commit/f2248f51da2acb733b548a7ae41ee8f577e33eda))
* **site:** reconcile the Vikunja project webhooks as their own tag-only play ([#4193](https://github.com/dryvist/ansible-proxmox-apps/issues/4193)) ([a163bbc](https://github.com/dryvist/ansible-proxmox-apps/commit/a163bbcbcdd023198c3c6cef9bab530a1cf3be56))
* **site:** run the OpenHands automation status read as its own tag-only play ([#4201](https://github.com/dryvist/ansible-proxmox-apps/issues/4201)) ([a6ac892](https://github.com/dryvist/ansible-proxmox-apps/commit/a6ac892e801ed47516d802b2388f33fcdccb21f4))
* **site:** run the Vikunja webhook status read as its own tag-only play ([#4188](https://github.com/dryvist/ansible-proxmox-apps/issues/4188)) ([6990e52](https://github.com/dryvist/ansible-proxmox-apps/commit/6990e52c6e4dfbe1cd38a0a02b10dead4d42d8dc))
* **status_stack:** render accepted status codes as code ranges ([#4043](https://github.com/dryvist/ansible-proxmox-apps/issues/4043)) ([07e4f57](https://github.com/dryvist/ansible-proxmox-apps/commit/07e4f57cb4710d1cdd12e1bd877a624aac1b4905))
* **status-post:** drop the GPU generation-rate row and scale percent sparklines from 0 to 100 ([#3840](https://github.com/dryvist/ansible-proxmox-apps/issues/3840)) ([541347c](https://github.com/dryvist/ansible-proxmox-apps/commit/541347cabb2cde1e8a6eb9462818b8265cd2b19a))
* **status-post:** post once a day over 24 h windows, lanes in one post only ([#4009](https://github.com/dryvist/ansible-proxmox-apps/issues/4009)) ([dd57aac](https://github.com/dryvist/ansible-proxmox-apps/commit/dd57aac8d965ae29dbc593d2f78e2756313b9022))
* **status:** remind while a heartbeat alert stays open ([#4250](https://github.com/dryvist/ansible-proxmox-apps/issues/4250)) ([e51d266](https://github.com/dryvist/ansible-proxmox-apps/commit/e51d266bb8ea1231083d699f784511683fbdfa23))
* **tests:** pass the Hermes cron suppress period into the cribl_stream pipelines render ([#3779](https://github.com/dryvist/ansible-proxmox-apps/issues/3779)) ([16b12e6](https://github.com/dryvist/ansible-proxmox-apps/commit/16b12e65c6576b5d93994fde80e26aea1ade8c5c))
* **tests:** reach Splunk HEC through its proxied name ([#4046](https://github.com/dryvist/ansible-proxmox-apps/issues/4046)) ([4d5e441](https://github.com/dryvist/ansible-proxmox-apps/commit/4d5e4417874be5d04a6fc8717501358d64132403))
* **vikunja:** build the project catalog once, before both share reconcilers ([#4084](https://github.com/dryvist/ansible-proxmox-apps/issues/4084)) ([e8c15cf](https://github.com/dryvist/ansible-proxmox-apps/commit/e8c15cf47c107aed838a1a67a8883cab44aba1fd))
* **vikunja:** fail the webhook readback assert cleanly when no webhook matches ([#4003](https://github.com/dryvist/ansible-proxmox-apps/issues/4003)) ([2d9a1f7](https://github.com/dryvist/ansible-proxmox-apps/commit/2d9a1f70242efee3cdeb9f66dfde5ce944ab9dff))
* **vikunja:** give the acceptance projects the tracker buckets ([#4153](https://github.com/dryvist/ansible-proxmox-apps/issues/4153)) ([ece81a6](https://github.com/dryvist/ansible-proxmox-apps/commit/ece81a62a777eb3435e46b9d3a493f685f002fbc))
* **vikunja:** keep a tier's allowlisted project shares during the reconcile ([#4045](https://github.com/dryvist/ansible-proxmox-apps/issues/4045)) ([dcda6f7](https://github.com/dryvist/ansible-proxmox-apps/commit/dcda6f74f7d8de59252dd526cdf112353b5782a3))
* **vikunja:** log in again before later token uses in the tier reconcile ([#3987](https://github.com/dryvist/ansible-proxmox-apps/issues/3987)) ([cf79086](https://github.com/dryvist/ansible-proxmox-apps/commit/cf79086bb49c99cb63c730cc269b5509182709a3))
* **vikunja:** name the OpenHands status labels openhands:running, openhands:done and openhands:failed ([#4177](https://github.com/dryvist/ansible-proxmox-apps/issues/4177)) ([c704259](https://github.com/dryvist/ansible-proxmox-apps/commit/c7042592d1bb674e1d6d3b60408cfce414efd8ed))
* **vikunja:** read share for the read-only service account on every owned project ([#3994](https://github.com/dryvist/ansible-proxmox-apps/issues/3994)) ([fe83991](https://github.com/dryvist/ansible-proxmox-apps/commit/fe83991af6acaa42a5889ccacda66b284b832a1d))
* **vikunja:** reconcile each board project through the owner session that manages it ([#4105](https://github.com/dryvist/ansible-proxmox-apps/issues/4105)) ([383d44c](https://github.com/dryvist/ansible-proxmox-apps/commit/383d44cc28e51c943018235d49c81520dc14a25b))
* **vikunja:** replace an API token whose key never reached OpenBao ([#4171](https://github.com/dryvist/ansible-proxmox-apps/issues/4171)) ([6c369bb](https://github.com/dryvist/ansible-proxmox-apps/commit/6c369bb3966d712c816f1ffabc9e1f20dafe3c59))
* **vikunja:** resolve the outside-project list of the role share check in its own task ([#4099](https://github.com/dryvist/ansible-proxmox-apps/issues/4099)) ([c416648](https://github.com/dryvist/ansible-proxmox-apps/commit/c416648b8131f863bcf23b498227c1d219745a88))
* **vikunja:** retry a sign-in the per-minute limit refused ([#4091](https://github.com/dryvist/ansible-proxmox-apps/issues/4091)) ([b000b90](https://github.com/dryvist/ansible-proxmox-apps/commit/b000b9050c94dacb99b2eb90be3b8c4483a2b62e))
* **vikunja:** run MCP token tasks before the project-share reconciles ([#3872](https://github.com/dryvist/ansible-proxmox-apps/issues/3872)) ([fcd847d](https://github.com/dryvist/ansible-proxmox-apps/commit/fcd847d80490bb61222fdcd357baf6d45cded38d))
* **vikunja:** send the OpenHands webhook to the guest's own address ([#4182](https://github.com/dryvist/ansible-proxmox-apps/issues/4182)) ([c686cd6](https://github.com/dryvist/ansible-proxmox-apps/commit/c686cd6a9d029ee69595916b8420de66cbe71530))
* **vikunja:** send the OpenHands webhook to the ingress events route over HTTPS ([#4191](https://github.com/dryvist/ansible-proxmox-apps/issues/4191)) ([f0e03e1](https://github.com/dryvist/ansible-proxmox-apps/commit/f0e03e1e106051a14652f4bf468d65e879a6d771))
* **vikunja:** share the OpenHands trigger project as its owning account ([#3874](https://github.com/dryvist/ansible-proxmox-apps/issues/3874)) ([ba0ca88](https://github.com/dryvist/ansible-proxmox-apps/commit/ba0ca884c431b47d7307dea872a44c516f27bb40))
* **youtrack:** use collection release v0.7.1 ([#4095](https://github.com/dryvist/ansible-proxmox-apps/issues/4095)) ([ab345a7](https://github.com/dryvist/ansible-proxmox-apps/commit/ab345a752638b65d7768e0e577b724a2afdb8ca4))
* **zammad:** add a separate gate for the app-agent publish ([#3805](https://github.com/dryvist/ansible-proxmox-apps/issues/3805)) ([bc2a96d](https://github.com/dryvist/ansible-proxmox-apps/commit/bc2a96d0cdbed8aa61aed00519f302531971e163))
* **zammad:** name the failing bootstrap fragment without its message ([#3821](https://github.com/dryvist/ansible-proxmox-apps/issues/3821)) ([8d420bc](https://github.com/dryvist/ansible-proxmox-apps/commit/8d420bc629a767b7cf8b524e6401e902a3bd0e8d))
* **zammad:** read the triage and clerk service values from the app document ([#4087](https://github.com/dryvist/ansible-proxmox-apps/issues/4087)) ([3380592](https://github.com/dryvist/ansible-proxmox-apps/commit/3380592984a50ef4a891468b0fc72ce595a0d682))
* **zammad:** release a declared API token value held by another row ([2da7d84](https://github.com/dryvist/ansible-proxmox-apps/commit/2da7d843884775e1bfd4d9f8c0d6b18441623603))
* **zammad:** skip the agent write-rights verify in check mode ([#3810](https://github.com/dryvist/ansible-proxmox-apps/issues/3810)) ([1647603](https://github.com/dryvist/ansible-proxmox-apps/commit/16476039d957e67e491b3b9f6da1e71b57be6065))
* **zammad:** skip the svc-agent-write rights verification in check mode ([1647603](https://github.com/dryvist/ansible-proxmox-apps/commit/16476039d957e67e491b3b9f6da1e71b57be6065))
* **zammad:** update the bootstrap fragment and its test ([#3832](https://github.com/dryvist/ansible-proxmox-apps/issues/3832)) ([2da7d84](https://github.com/dryvist/ansible-proxmox-apps/commit/2da7d843884775e1bfd4d9f8c0d6b18441623603))
* **zammad:** use character classes in the agent-write verify pattern ([#3845](https://github.com/dryvist/ansible-proxmox-apps/issues/3845)) ([59a7c21](https://github.com/dryvist/ansible-proxmox-apps/commit/59a7c214c92fbc7fd49ae0061ca8a1f9ba5d6dd2))
* **zammad:** verify agent-write rights through rails runner ([#3841](https://github.com/dryvist/ansible-proxmox-apps/issues/3841)) ([4796472](https://github.com/dryvist/ansible-proxmox-apps/commit/4796472ee4af2c478f39f28d1ba8fe601ea63b30))


### Performance

* **grafana_stack:** fetch community dashboards only when their pinned list changes ([#4236](https://github.com/dryvist/ansible-proxmox-apps/issues/4236)) ([06320b4](https://github.com/dryvist/ansible-proxmox-apps/commit/06320b43a9b3f26de33366c147fa5467868923b4))
* **grafana_stack:** render alerting provisioning on the controller and ship it once ([#4234](https://github.com/dryvist/ansible-proxmox-apps/issues/4234)) ([6a5e8f3](https://github.com/dryvist/ansible-proxmox-apps/commit/6a5e8f3f58232baaa2e9a12b96fa7753a8d561c7))
* **vikunja:** read tier permissions and tier values from the controller ([#4048](https://github.com/dryvist/ansible-proxmox-apps/issues/4048)) ([182ff02](https://github.com/dryvist/ansible-proxmox-apps/commit/182ff02e93294611379bdf8617a174f3db9c8f06))
* **vikunja:** walk each app-agent parent chain in one step ([#4162](https://github.com/dryvist/ansible-proxmox-apps/issues/4162)) ([8453e6b](https://github.com/dryvist/ansible-proxmox-apps/commit/8453e6b3cd5f91885969dff175685bf9e5a69ebe))

## [5.121.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.120.1...v5.121.0) (2026-12-07)


### Features

* **agent:** zcode run j-4f91478278eeab31 ([0fb08ba](https://github.com/dryvist/ansible-proxmox-apps/commit/0fb08bad6dd24e416dd2dc266d95e3cc1e70c6df))


### Bug Fixes

* **grafana_stack:** alert on GPU engine, DCGM and node exporter jobs with a 15m target-down rule ([#4385](https://github.com/dryvist/ansible-proxmox-apps/issues/4385)) ([a613676](https://github.com/dryvist/ansible-proxmox-apps/commit/a6136765fbe2108201270ad33a067c812978f1fe))
* **grafana_stack:** fire probe-down and target-down rules for a series that reports 0 ([#4408](https://github.com/dryvist/ansible-proxmox-apps/issues/4408)) ([0fb08ba](https://github.com/dryvist/ansible-proxmox-apps/commit/0fb08bad6dd24e416dd2dc266d95e3cc1e70c6df))

## [5.120.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.120.0...v5.120.1) (2026-12-07)


### Bug Fixes

* **object_storage:** show a sanitised error when bucket setup fails ([#4407](https://github.com/dryvist/ansible-proxmox-apps/issues/4407)) ([d70cbee](https://github.com/dryvist/ansible-proxmox-apps/commit/d70cbeee796abecf953969f9ad2658a0f40de8f4))

## [5.120.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.119.1...v5.120.0) (2026-12-07)


### Features

* **cribl_edge:** keep every traefik access line ([#4403](https://github.com/dryvist/ansible-proxmox-apps/issues/4403)) ([508b051](https://github.com/dryvist/ansible-proxmox-apps/commit/508b051a3a9edfd7ef48d71beb9f7a52b62263d4))


### Bug Fixes

* **github_runner_arc:** ensure k3s has FQDN facts ([#4405](https://github.com/dryvist/ansible-proxmox-apps/issues/4405)) ([778591b](https://github.com/dryvist/ansible-proxmox-apps/commit/778591bebb52b00131ffd38b77d220bb0b809347))

## [5.119.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.119.0...v5.119.1) (2026-12-07)


### Bug Fixes

* **github_runner_arc:** use upstream single-node k3s setup ([#4383](https://github.com/dryvist/ansible-proxmox-apps/issues/4383)) ([187d724](https://github.com/dryvist/ansible-proxmox-apps/commit/187d724bce3d2671d4ddf4b7517abd7fdbb51a74))

## [5.119.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.118.0...v5.119.0) (2026-12-07)


### Features

* **cribl_stream:** suppress repeating lines on the Langfuse container log input ([#4398](https://github.com/dryvist/ansible-proxmox-apps/issues/4398)) ([d689c48](https://github.com/dryvist/ansible-proxmox-apps/commit/d689c483ed2255b9eead0789da634d3299ffe6b4))

## [5.118.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.117.0...v5.118.0) (2026-12-07)


### Features

* **cribl_stream:** roll up OTel metrics and thin scrapes on the Splunk leg ([#4378](https://github.com/dryvist/ansible-proxmox-apps/issues/4378)) ([a6c6421](https://github.com/dryvist/ansible-proxmox-apps/commit/a6c64217d2f2ad4e45573c7ee2907647bc570b8c))

## [5.117.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.116.4...v5.117.0) (2026-12-07)


### Features

* **object_storage:** take bucket credential paths from the secrets arrangement ([#4382](https://github.com/dryvist/ansible-proxmox-apps/issues/4382)) ([e96c8f9](https://github.com/dryvist/ansible-proxmox-apps/commit/e96c8f97d40955f49958a2ba167c752f82225deb))

## [5.116.4](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.116.3...v5.116.4) (2026-12-07)


### Bug Fixes

* **cribl_stream:** read the Langfuse key pair from the Langfuse service leaf's generated field names ([#4379](https://github.com/dryvist/ansible-proxmox-apps/issues/4379)) ([fdd9974](https://github.com/dryvist/ansible-proxmox-apps/commit/fdd9974ce643f871aee20684a7826659fb17fd14))

## [5.116.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.116.2...v5.116.3) (2026-12-07)


### Bug Fixes

* **cribl_stream:** replace encrypted reasoning blobs with a marker on the ai_stamp Splunk leg ([#4373](https://github.com/dryvist/ansible-proxmox-apps/issues/4373)) ([1d75a09](https://github.com/dryvist/ansible-proxmox-apps/commit/1d75a09a6cb57b58a804ef281b135cb991340526))

## [5.116.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.116.1...v5.116.2) (2026-12-07)


### Bug Fixes

* **github_runner_arc:** gather the facts the k3s role reads ([#4372](https://github.com/dryvist/ansible-proxmox-apps/issues/4372)) ([def00a4](https://github.com/dryvist/ansible-proxmox-apps/commit/def00a4adabbb8132aca36e80fa476b5dfaa8077))

## [5.116.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.116.0...v5.116.1) (2026-12-07)


### Bug Fixes

* **cribl_stream:** pass only consumed events into the macOS fan-out pack ([#4368](https://github.com/dryvist/ansible-proxmox-apps/issues/4368)) ([8ef1850](https://github.com/dryvist/ansible-proxmox-apps/commit/8ef1850f54bbb2935a8db892996abe9526c9ab62))

## [5.116.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.115.0...v5.116.0) (2026-12-07)


### Features

* **prometheus_stack:** enable the quota exporter ([#4362](https://github.com/dryvist/ansible-proxmox-apps/issues/4362)) ([f57dfb1](https://github.com/dryvist/ansible-proxmox-apps/commit/f57dfb1c479398fe48e9da246d650e71dd34adac))

## [5.115.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.114.0...v5.115.0) (2026-12-07)


### Features

* **hatchet_docker:** ask Pepper one small judgment at a time in the work loop ([#4361](https://github.com/dryvist/ansible-proxmox-apps/issues/4361)) ([19475d7](https://github.com/dryvist/ansible-proxmox-apps/commit/19475d7d3016c10c7f9373969c6a619ff630cd3e))


### Bug Fixes

* **github_runner:** expose runner defaults to the ARC scale sets ([#4358](https://github.com/dryvist/ansible-proxmox-apps/issues/4358)) ([8693c58](https://github.com/dryvist/ansible-proxmox-apps/commit/8693c581f8624100b4bb491640354806fd087ffe))

## [5.114.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.113.1...v5.114.0) (2026-12-07)


### Features

* **hatchet_docker:** add the work-loop worker (intake, dispatch, audit) ([#4357](https://github.com/dryvist/ansible-proxmox-apps/issues/4357)) ([ef25a54](https://github.com/dryvist/ansible-proxmox-apps/commit/ef25a543c5a31f01f4b0106a6fc705375784cfe4))

## [5.113.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.113.0...v5.113.1) (2026-12-07)


### Bug Fixes

* **github-runner-arc:** run the scale sets under the runner converge tag ([#4352](https://github.com/dryvist/ansible-proxmox-apps/issues/4352)) ([8a2b145](https://github.com/dryvist/ansible-proxmox-apps/commit/8a2b145c5de6c66004e8470015030e11caccf179))

## [5.113.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.112.0...v5.113.0) (2026-12-07)


### Features

* **github-runner-arc:** give the enterprise token to the scale sets only ([#4349](https://github.com/dryvist/ansible-proxmox-apps/issues/4349)) ([5440b60](https://github.com/dryvist/ansible-proxmox-apps/commit/5440b6088fca7d405b033baf51f452cf466ea9f7))

## [5.112.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.111.0...v5.112.0) (2026-12-07)


### Features

* **agent:** opencode-qwen run j-defb1761eba5a9f3 ([bbaef1a](https://github.com/dryvist/ansible-proxmox-apps/commit/bbaef1acded03470e8a896fedff0f969e2a573d6))
* **technitium_dns:** forward the parent apex domain to the gateway ([#4339](https://github.com/dryvist/ansible-proxmox-apps/issues/4339)) ([bbaef1a](https://github.com/dryvist/ansible-proxmox-apps/commit/bbaef1acded03470e8a896fedff0f969e2a573d6))


### Bug Fixes

* **github_runner:** format the host memory expression for the Jinja spacing rule ([#4346](https://github.com/dryvist/ansible-proxmox-apps/issues/4346)) ([22959a1](https://github.com/dryvist/ansible-proxmox-apps/commit/22959a17fa961463a09db74f0bc82092c58cd3ac))

## [5.111.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.110.0...v5.111.0) (2026-12-06)


### Features

* **technitium_dns:** pin the Split Horizon app zip sha256 ([#4343](https://github.com/dryvist/ansible-proxmox-apps/issues/4343)) ([f6212f0](https://github.com/dryvist/ansible-proxmox-apps/commit/f6212f0602e67912800a588884b7a174472ca96c))

## [5.110.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.109.0...v5.110.0) (2026-12-06)


### Features

* **agent:** opencode-qwen run j-56c380f490ece2a9 ([19f690b](https://github.com/dryvist/ansible-proxmox-apps/commit/19f690bf79dfefb6b93e37f61dd2ccc5a5c8869c))
* **technitium:** add apex-domain conditional forwarder support ([#4335](https://github.com/dryvist/ansible-proxmox-apps/issues/4335)) ([19f690b](https://github.com/dryvist/ansible-proxmox-apps/commit/19f690bf79dfefb6b93e37f61dd2ccc5a5c8869c))

## [5.109.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.108.3...v5.109.0) (2026-12-06)


### Features

* per-VLAN ingress for keepalived, Traefik local-first and Split Horizon ([#4334](https://github.com/dryvist/ansible-proxmox-apps/issues/4334)) ([18ceabb](https://github.com/dryvist/ansible-proxmox-apps/commit/18ceabbe92e323ee7cdc6f513b41f9b9155555f2))

## [5.108.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.108.2...v5.108.3) (2026-12-06)


### Bug Fixes

* **cribl_stream:** deploy GitHub Actions collection jobs in jobs.yml ([#4325](https://github.com/dryvist/ansible-proxmox-apps/issues/4325)) ([b06c13d](https://github.com/dryvist/ansible-proxmox-apps/commit/b06c13d1580e34aed435553be23c4c979fea1dbe))

## [5.108.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.108.1...v5.108.2) (2026-12-06)


### Bug Fixes

* **grafana_stack:** fetch dashboards at floating v1 ([#4327](https://github.com/dryvist/ansible-proxmox-apps/issues/4327)) ([e31484c](https://github.com/dryvist/ansible-proxmox-apps/commit/e31484cd21efa9d97fd7919c3fd01966f25ee486))

## [5.108.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.108.0...v5.108.1) (2026-12-06)


### Bug Fixes

* **github-runner:** keep the enterprise name key from the env document ([#4315](https://github.com/dryvist/ansible-proxmox-apps/issues/4315)) ([8d3e80c](https://github.com/dryvist/ansible-proxmox-apps/commit/8d3e80c8ed7ce80489b6c3e91a9e27f660bf9020))

## [5.108.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.107.1...v5.108.0) (2026-12-06)


### Features

* **ntfy_docker:** add a semaphore message template ([#4311](https://github.com/dryvist/ansible-proxmox-apps/issues/4311)) ([11abc57](https://github.com/dryvist/ansible-proxmox-apps/commit/11abc57da4cd470b8c7998dd01f4c2d60a048188))

## [5.107.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.107.0...v5.107.1) (2026-12-06)


### Bug Fixes

* **github_runner_arc:** state the memory bound as requests, not limits ([#4306](https://github.com/dryvist/ansible-proxmox-apps/issues/4306)) ([efbfd8f](https://github.com/dryvist/ansible-proxmox-apps/commit/efbfd8fc72e2e5290199d1bae29b7405a2139407))
* **github-runner:** size the capacity gate from the declared guest memory ([#4303](https://github.com/dryvist/ansible-proxmox-apps/issues/4303)) ([5284d1f](https://github.com/dryvist/ansible-proxmox-apps/commit/5284d1fb8c316c6ec00d958647b52385f4b69862))

## [5.107.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.106.0...v5.107.0) (2026-12-06)


### Features

* **cribl_stream:** derive Hermes model-call and Hindsight metrics from logs ([#4292](https://github.com/dryvist/ansible-proxmox-apps/issues/4292)) ([41d13dd](https://github.com/dryvist/ansible-proxmox-apps/commit/41d13dd81698f1019ac89a524ad6cc1e630231d7))
* **cribl_stream:** enable the GitHub Actions metrics collector by default ([#4293](https://github.com/dryvist/ansible-proxmox-apps/issues/4293)) ([7eeb065](https://github.com/dryvist/ansible-proxmox-apps/commit/7eeb0657365929e58f90ac40d661cdc35c7f2808))
* **github_runner_arc:** enterprise target and a list of scale sets ([#4301](https://github.com/dryvist/ansible-proxmox-apps/issues/4301)) ([1b2e914](https://github.com/dryvist/ansible-proxmox-apps/commit/1b2e914689ceb3cf121b0acbebbb42ccf69cc52b))
* **github_runner:** register the main pool at enterprise scope when configured ([#4298](https://github.com/dryvist/ansible-proxmox-apps/issues/4298)) ([b8f1716](https://github.com/dryvist/ansible-proxmox-apps/commit/b8f1716fe90366c0b3836c0407594609552869d3))
* **github-runner-arc:** declare the scale sets for the second CI guest ([#4304](https://github.com/dryvist/ansible-proxmox-apps/issues/4304)) ([b2bb1c5](https://github.com/dryvist/ansible-proxmox-apps/commit/b2bb1c57327181256b68ba34d6fb5965951f828d))


### Bug Fixes

* **github-runner:** fit fifteen slots on the second CI guest inside the capacity gate ([#4302](https://github.com/dryvist/ansible-proxmox-apps/issues/4302)) ([0d1e9a8](https://github.com/dryvist/ansible-proxmox-apps/commit/0d1e9a8ffefb2aa40921cc592d5ea9c68da06814))
* **prometheus_stack:** give slow media scrapes 55 seconds ([#4299](https://github.com/dryvist/ansible-proxmox-apps/issues/4299)) ([b437914](https://github.com/dryvist/ansible-proxmox-apps/commit/b43791413e1911d7711eb7d1a6583ad50a64307f))

## [5.106.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.105.0...v5.106.0) (2026-12-05)


### Features

* **agent:** qwen-code run j-eb47780fadab1875 ([5549b86](https://github.com/dryvist/ansible-proxmox-apps/commit/5549b8699016f92c8c347be901acabcaac7ec862))
* **status-post:** report GPU utilization over the last hour with busy slots ([#4289](https://github.com/dryvist/ansible-proxmox-apps/issues/4289)) ([5549b86](https://github.com/dryvist/ansible-proxmox-apps/commit/5549b8699016f92c8c347be901acabcaac7ec862))


### Bug Fixes

* **deps:** update dependency jpe-ansible/homelab-contracts to v5.85.3 ([#4274](https://github.com/dryvist/ansible-proxmox-apps/issues/4274)) ([9b67d6f](https://github.com/dryvist/ansible-proxmox-apps/commit/9b67d6fdc01794277042e6f5de76f5eaaab16f2b))
* **grafana:** evaluate Hermes alert rules against VictoriaMetrics ([#4276](https://github.com/dryvist/ansible-proxmox-apps/issues/4276)) ([03e94d3](https://github.com/dryvist/ansible-proxmox-apps/commit/03e94d3d1b3d25678cd90b56a020ae2bccc52bd2))
* **grafana:** stop critical alert flapping and duplicate Hermes pages ([#4279](https://github.com/dryvist/ansible-proxmox-apps/issues/4279)) ([6eaa145](https://github.com/dryvist/ansible-proxmox-apps/commit/6eaa14582c3f4236fb540b87128a91bb8e4a2ab5))
* **ntfy:** cap Slack fan-out posts at 800 characters ([#4278](https://github.com/dryvist/ansible-proxmox-apps/issues/4278)) ([366bdef](https://github.com/dryvist/ansible-proxmox-apps/commit/366bdef2248cfa0562c5cf74e4f9f9e2b12cd481))
* **openhands:** hold cryptography below 51 for the OpenHands services ([#4281](https://github.com/dryvist/ansible-proxmox-apps/issues/4281)) ([422ee3a](https://github.com/dryvist/ansible-proxmox-apps/commit/422ee3ae44784530d9fcd6918f0c754115d0eb8f))

## [5.105.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.104.0...v5.105.0) (2026-12-04)


### Features

* **media:** report the child converge's play timings and failures ([#4269](https://github.com/dryvist/ansible-proxmox-apps/issues/4269)) ([3f3a78a](https://github.com/dryvist/ansible-proxmox-apps/commit/3f3a78a75e9b8a66b7e5052c6b1428cafc7051a9))

## [5.104.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.103.1...v5.104.0) (2026-12-04)


### Features

* **agent:** zcode run j-b94b1a22d7a5d81f ([e2a85e3](https://github.com/dryvist/ansible-proxmox-apps/commit/e2a85e335ead1a998a61e02ac359dd1b76cbd5fc))
* **openhands:** set aside the agent server stores on request and store every value again ([#4260](https://github.com/dryvist/ansible-proxmox-apps/issues/4260)) ([164d37d](https://github.com/dryvist/ansible-proxmox-apps/commit/164d37d83f9668cf0304b5683f0515b2c8aea7db))


### Bug Fixes

* **openhands:** never replace a launcher secret key already on disk ([#4259](https://github.com/dryvist/ansible-proxmox-apps/issues/4259)) ([1e283d3](https://github.com/dryvist/ansible-proxmox-apps/commit/1e283d3225e0434c1a1541a9f5b077c06c616f9b))
* point homelab-contracts references at jpe-ansible ([#4262](https://github.com/dryvist/ansible-proxmox-apps/issues/4262)) ([e2a85e3](https://github.com/dryvist/ansible-proxmox-apps/commit/e2a85e335ead1a998a61e02ac359dd1b76cbd5fc))

## [5.103.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.103.0...v5.103.1) (2026-12-04)


### Bug Fixes

* **openhands:** delete retired agent profiles on each converge ([#4256](https://github.com/dryvist/ansible-proxmox-apps/issues/4256)) ([3d010e6](https://github.com/dryvist/ansible-proxmox-apps/commit/3d010e676669733d6c331157749fd8a4d7aa0102))
* **openhands:** retry the status report's first API call after a restart ([#4254](https://github.com/dryvist/ansible-proxmox-apps/issues/4254)) ([57e54b4](https://github.com/dryvist/ansible-proxmox-apps/commit/57e54b4e1eb6f41cdf549017434cfdd18ee47868))
* **openhands:** turn off Agent Canvas product telemetry ([#4255](https://github.com/dryvist/ansible-proxmox-apps/issues/4255)) ([7155d2b](https://github.com/dryvist/ansible-proxmox-apps/commit/7155d2b60843bd78c269bf6c749fd4f4c704e100))
* **status:** remind while a heartbeat alert stays open ([#4250](https://github.com/dryvist/ansible-proxmox-apps/issues/4250)) ([e51d266](https://github.com/dryvist/ansible-proxmox-apps/commit/e51d266bb8ea1231083d699f784511683fbdfa23))

## [5.103.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.102.1...v5.103.0) (2026-12-03)


### Features

* **media:** forward extra variables to the media-stack child run ([#4240](https://github.com/dryvist/ansible-proxmox-apps/issues/4240)) ([a15e09d](https://github.com/dryvist/ansible-proxmox-apps/commit/a15e09d8799e03837e2b5ca83fa95f653e36e4de))

## [5.102.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.102.0...v5.102.1) (2026-12-02)


### Performance

* **grafana_stack:** fetch community dashboards only when their pinned list changes ([#4236](https://github.com/dryvist/ansible-proxmox-apps/issues/4236)) ([06320b4](https://github.com/dryvist/ansible-proxmox-apps/commit/06320b43a9b3f26de33366c147fa5467868923b4))

## [5.102.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.101.0...v5.102.0) (2026-12-02)


### Features

* **grafana_stack:** deploy the OpenHands automation-run alert from grafana-dashboards v1.52.0 ([#4231](https://github.com/dryvist/ansible-proxmox-apps/issues/4231)) ([a508ab7](https://github.com/dryvist/ansible-proxmox-apps/commit/a508ab77bf0ab0364b8c63ca8e946e3bff5b7a31))
* **openhands:** count automation runs by status from trace spans ([#4230](https://github.com/dryvist/ansible-proxmox-apps/issues/4230)) ([5d1be0a](https://github.com/dryvist/ansible-proxmox-apps/commit/5d1be0a190be88fa5e9dd3dfadd84594b3185e87))
* **openhands:** show turn-delivery lines in the automation status report ([#4228](https://github.com/dryvist/ansible-proxmox-apps/issues/4228)) ([ec0bbb1](https://github.com/dryvist/ansible-proxmox-apps/commit/ec0bbb13e955790579be5ff6a3268e6ed7c6b2d6))


### Bug Fixes

* **grafana_stack:** pin grafana-dashboards v1.52.1 ([#4232](https://github.com/dryvist/ansible-proxmox-apps/issues/4232)) ([dc28625](https://github.com/dryvist/ansible-proxmox-apps/commit/dc286254a16f2f319d55c6fc113eaeeeb82b937d))
* **grafana_stack:** pin grafana-dashboards v1.52.2 ([#4233](https://github.com/dryvist/ansible-proxmox-apps/issues/4233)) ([1655122](https://github.com/dryvist/ansible-proxmox-apps/commit/1655122a66793b787acbcfe1308fda14d12a4b93))


### Performance

* **grafana_stack:** render alerting provisioning on the controller and ship it once ([#4234](https://github.com/dryvist/ansible-proxmox-apps/issues/4234)) ([6a5e8f3](https://github.com/dryvist/ansible-proxmox-apps/commit/6a5e8f3f58232baaa2e9a12b96fa7753a8d561c7))

## [5.101.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.100.0...v5.101.0) (2026-12-01)


### Features

* **grafana_stack:** add a read-only grafana_alert_status tag ([#4226](https://github.com/dryvist/ansible-proxmox-apps/issues/4226)) ([b2f7995](https://github.com/dryvist/ansible-proxmox-apps/commit/b2f799597b7ceafca7402fc9b93d6fffcc1d9c06))
* **grafana_stack:** add an on-demand grafana_stack_restart tag ([#4224](https://github.com/dryvist/ansible-proxmox-apps/issues/4224)) ([8d9baff](https://github.com/dryvist/ansible-proxmox-apps/commit/8d9baff56a64687065ffe06ff2829e5012377e91))
* **grafana_stack:** deploy the OpenHands delivery alert from grafana-dashboards v1.51.0 ([#4220](https://github.com/dryvist/ansible-proxmox-apps/issues/4220)) ([b6acd77](https://github.com/dryvist/ansible-proxmox-apps/commit/b6acd77727f9dd91ffa0afac489a777a9d49d743))
* **grafana_stack:** page when OpenHands refuses a webhook delivery ([#4218](https://github.com/dryvist/ansible-proxmox-apps/issues/4218)) ([2c1cf3b](https://github.com/dryvist/ansible-proxmox-apps/commit/2c1cf3b7aeb9a5bffd05013ac3e438c4813994f9))
* **vikunja:** add an opt-in OpenHands events probe ([#4225](https://github.com/dryvist/ansible-proxmox-apps/issues/4225)) ([164f51b](https://github.com/dryvist/ansible-proxmox-apps/commit/164f51bc0d6a75a4ca885404f5e5d35af722541d))

## [5.100.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.99.0...v5.100.0) (2026-12-01)


### Features

* **openhands:** give Vikunja task runs a fresh GitHub installation token ([#4212](https://github.com/dryvist/ansible-proxmox-apps/issues/4212)) ([e68ce3b](https://github.com/dryvist/ansible-proxmox-apps/commit/e68ce3bd7af06ba36ae16f15e06469ba80eb7be4))


### Bug Fixes

* **openhands:** read automation prompts from ai-llm-prompts v1.159.7 ([#4216](https://github.com/dryvist/ansible-proxmox-apps/issues/4216)) ([bb9326b](https://github.com/dryvist/ansible-proxmox-apps/commit/bb9326bb14dabf87db93ff99416723239188adf0))
* **openhands:** show stored secret names and key agent journal in automation status ([#4214](https://github.com/dryvist/ansible-proxmox-apps/issues/4214)) ([9d75a17](https://github.com/dryvist/ansible-proxmox-apps/commit/9d75a17d3f1c80d35f2e8f81e3c0a60dbc28046f))
* **openhands:** show the newest run's last conversation events in automation status ([#4215](https://github.com/dryvist/ansible-proxmox-apps/issues/4215)) ([54d5211](https://github.com/dryvist/ansible-proxmox-apps/commit/54d5211155572e5dcde77ea3f7e2802eda701686))

## [5.99.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.98.1...v5.99.0) (2026-11-30)


### Features

* **openhands:** report the newest automation run's conversation events ([#4203](https://github.com/dryvist/ansible-proxmox-apps/issues/4203)) ([cc66010](https://github.com/dryvist/ansible-proxmox-apps/commit/cc660100bc2632ce0def2d934bf3e476ccf5d50e))
* **vikunja:** add the openhands agent role that reads one task and comments on it ([#4205](https://github.com/dryvist/ansible-proxmox-apps/issues/4205)) ([f8f8d06](https://github.com/dryvist/ansible-proxmox-apps/commit/f8f8d0647ead2d9c8126ddbd29dc4f0fad9c1245))


### Bug Fixes

* **openhands:** hand Vikunja task runs the router key for the clerk instead of tracker and GitHub tokens ([#4204](https://github.com/dryvist/ansible-proxmox-apps/issues/4204)) ([90729bb](https://github.com/dryvist/ansible-proxmox-apps/commit/90729bb5cd3c5f1a9ceaf9e0375cd2f6e89af85b))
* **site:** run the OpenHands automation status read as its own tag-only play ([#4201](https://github.com/dryvist/ansible-proxmox-apps/issues/4201)) ([a6ac892](https://github.com/dryvist/ansible-proxmox-apps/commit/a6ac892e801ed47516d802b2388f33fcdccb21f4))

## [5.98.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.98.0...v5.98.1) (2026-11-29)


### Bug Fixes

* **site:** reconcile the Vikunja project webhooks as their own tag-only play ([#4193](https://github.com/dryvist/ansible-proxmox-apps/issues/4193)) ([a163bbc](https://github.com/dryvist/ansible-proxmox-apps/commit/a163bbcbcdd023198c3c6cef9bab530a1cf3be56))
* **site:** run the Vikunja webhook status read as its own tag-only play ([#4188](https://github.com/dryvist/ansible-proxmox-apps/issues/4188)) ([6990e52](https://github.com/dryvist/ansible-proxmox-apps/commit/6990e52c6e4dfbe1cd38a0a02b10dead4d42d8dc))
* **vikunja:** send the OpenHands webhook to the ingress events route over HTTPS ([#4191](https://github.com/dryvist/ansible-proxmox-apps/issues/4191)) ([f0e03e1](https://github.com/dryvist/ansible-proxmox-apps/commit/f0e03e1e106051a14652f4bf468d65e879a6d771))

## [5.98.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.97.0...v5.98.0) (2026-11-29)


### Features

* **openhands:** report the Vikunja task automation's source, runs and events log on a read-only tag ([#4179](https://github.com/dryvist/ansible-proxmox-apps/issues/4179)) ([ef781df](https://github.com/dryvist/ansible-proxmox-apps/commit/ef781df4867f18d699f180abe88657c1cf270484))
* **site:** refuse a tags-only launch that names no tags ([#4184](https://github.com/dryvist/ansible-proxmox-apps/issues/4184)) ([15a7361](https://github.com/dryvist/ansible-proxmox-apps/commit/15a73618ad67f9c2924019671ec563effa454071))
* **vikunja:** report the declared project webhooks and Vikunja's webhook log on a read-only tag ([#4180](https://github.com/dryvist/ansible-proxmox-apps/issues/4180)) ([1365c88](https://github.com/dryvist/ansible-proxmox-apps/commit/1365c88124b4d4d9ae7e88a937f14d16baa44863))


### Bug Fixes

* **vikunja:** name the OpenHands status labels openhands:running, openhands:done and openhands:failed ([#4177](https://github.com/dryvist/ansible-proxmox-apps/issues/4177)) ([c704259](https://github.com/dryvist/ansible-proxmox-apps/commit/c7042592d1bb674e1d6d3b60408cfce414efd8ed))
* **vikunja:** send the OpenHands webhook to the guest's own address ([#4182](https://github.com/dryvist/ansible-proxmox-apps/issues/4182)) ([c686cd6](https://github.com/dryvist/ansible-proxmox-apps/commit/c686cd6a9d029ee69595916b8420de66cbe71530))

## [5.97.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.96.0...v5.97.0) (2026-11-29)


### Features

* **openhands:** run the Vikunja task automation on a signed Vikunja webhook ([#4155](https://github.com/dryvist/ansible-proxmox-apps/issues/4155)) ([6a4f4c2](https://github.com/dryvist/ansible-proxmox-apps/commit/6a4f4c2aa77c72a75eab910a0f35d11105bb7191))
* **vikunja:** send OpenHands trigger project task events to the OpenHands event source ([#4168](https://github.com/dryvist/ansible-proxmox-apps/issues/4168)) ([9faa457](https://github.com/dryvist/ansible-proxmox-apps/commit/9faa457828d5a82d3715bffd632f07fa08552dc5))


### Bug Fixes

* **openhands:** keep the Vikunja task automation timeout within the 1800 s cap ([#4174](https://github.com/dryvist/ansible-proxmox-apps/issues/4174)) ([61841ea](https://github.com/dryvist/ansible-proxmox-apps/commit/61841eaf288456b5da75da91a09b39c59666235f))
* **openhands:** read the event source list from the webhooks field ([#4172](https://github.com/dryvist/ansible-proxmox-apps/issues/4172)) ([93e4ae3](https://github.com/dryvist/ansible-proxmox-apps/commit/93e4ae364b91ee6742c6737efc7736d234adbafe))
* **openhands:** send the event source signing secret only when creating it ([#4175](https://github.com/dryvist/ansible-proxmox-apps/issues/4175)) ([b8411df](https://github.com/dryvist/ansible-proxmox-apps/commit/b8411df7b289552c40bc23b9ab00d11870986519))
* **run-ansible:** resolve the contracts release over git instead of the GitHub API ([#4169](https://github.com/dryvist/ansible-proxmox-apps/issues/4169)) ([1a32921](https://github.com/dryvist/ansible-proxmox-apps/commit/1a32921914f66f848786846924d71dfe80b3ccc4))
* **vikunja:** replace an API token whose key never reached OpenBao ([#4171](https://github.com/dryvist/ansible-proxmox-apps/issues/4171)) ([6c369bb](https://github.com/dryvist/ansible-proxmox-apps/commit/6c369bb3966d712c816f1ffabc9e1f20dafe3c59))

## [5.96.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.95.0...v5.96.0) (2026-11-29)


### Features

* **zammad:** publish the clerk token to its own agent tier leaf ([#4159](https://github.com/dryvist/ansible-proxmox-apps/issues/4159)) ([85a0fea](https://github.com/dryvist/ansible-proxmox-apps/commit/85a0feaaabe6c0bbea792cceaa5c890d91cd1d7e))


### Performance

* **vikunja:** walk each app-agent parent chain in one step ([#4162](https://github.com/dryvist/ansible-proxmox-apps/issues/4162)) ([8453e6b](https://github.com/dryvist/ansible-proxmox-apps/commit/8453e6b3cd5f91885969dff175685bf9e5a69ebe))

## [5.95.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.94.0...v5.95.0) (2026-11-29)


### Features

* **vikunja:** let a task webhook row sign with its own secret ([#4156](https://github.com/dryvist/ansible-proxmox-apps/issues/4156)) ([e46ca01](https://github.com/dryvist/ansible-proxmox-apps/commit/e46ca010920234264524a96e3a8090cefce6dd2f))


### Bug Fixes

* **vikunja:** give the acceptance projects the tracker buckets ([#4153](https://github.com/dryvist/ansible-proxmox-apps/issues/4153)) ([ece81a6](https://github.com/dryvist/ansible-proxmox-apps/commit/ece81a62a777eb3435e46b9d3a493f685f002fbc))

## [5.94.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.93.4...v5.94.0) (2026-11-28)


### Features

* **openhands:** load scheduled automations alone and dispatch one on demand ([#4146](https://github.com/dryvist/ansible-proxmox-apps/issues/4146)) ([f5eb067](https://github.com/dryvist/ansible-proxmox-apps/commit/f5eb06719742227e2b703e26817a784166e93adf))
* **openhands:** show conversation container output when the automation load fails ([#4148](https://github.com/dryvist/ansible-proxmox-apps/issues/4148)) ([a4963cb](https://github.com/dryvist/ansible-proxmox-apps/commit/a4963cb59fd28bb85245ff49ee313e90774d0b32))


### Bug Fixes

* **openhands:** hide the dispatch assert item, probe name resolution ([#4149](https://github.com/dryvist/ansible-proxmox-apps/issues/4149)) ([85c1428](https://github.com/dryvist/ansible-proxmox-apps/commit/85c1428b2d40687d15588438d6a1f921ec7ffeb9))
* **openhands:** send conversation containers through the sandbox proxy ([#4151](https://github.com/dryvist/ansible-proxmox-apps/issues/4151)) ([045409d](https://github.com/dryvist/ansible-proxmox-apps/commit/045409de4020532491feb59726bb63bcb5274f1c))
* **openhands:** short resolver timeout for conversation containers ([#4150](https://github.com/dryvist/ansible-proxmox-apps/issues/4150)) ([8983ebb](https://github.com/dryvist/ansible-proxmox-apps/commit/8983ebb0c877cf0ded4180f0704b4e8f42555d3c))

## [5.93.4](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.93.3...v5.93.4) (2026-11-28)


### Bug Fixes

* **raw_cache:** pin nginx 1.30.8, the current stable release ([#4141](https://github.com/dryvist/ansible-proxmox-apps/issues/4141)) ([78e2895](https://github.com/dryvist/ansible-proxmox-apps/commit/78e2895051afc376dfa8980c81c53abeb77b610f))

## [5.93.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.93.2...v5.93.3) (2026-11-28)


### Bug Fixes

* **openhands:** show the launcher journal when the agent server stays down after its restart ([#4138](https://github.com/dryvist/ansible-proxmox-apps/issues/4138)) ([58a067f](https://github.com/dryvist/ansible-proxmox-apps/commit/58a067f89f5aa88f3aa59907c062388e54db399a))

## [5.93.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.93.1...v5.93.2) (2026-11-28)


### Bug Fixes

* **package-caches:** gather facts explicitly before the cache roles ([#4135](https://github.com/dryvist/ansible-proxmox-apps/issues/4135)) ([348070a](https://github.com/dryvist/ansible-proxmox-apps/commit/348070a588c5fc08d18800b84137c7ca90e19890))

## [5.93.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.93.0...v5.93.1) (2026-11-28)


### Bug Fixes

* **node:** fetch the pinned Node.js runtimes through the raw cache ([#4131](https://github.com/dryvist/ansible-proxmox-apps/issues/4131)) ([9e980ec](https://github.com/dryvist/ansible-proxmox-apps/commit/9e980ecedf75db6a1168e8dbd349022de0a9bdc2))
* **openhands:** drop ingress retries from the failed-load journal ([#4130](https://github.com/dryvist/ansible-proxmox-apps/issues/4130)) ([8f7acc9](https://github.com/dryvist/ansible-proxmox-apps/commit/8f7acc9be4e2190dd8eb1c1879f5ae59e41e3e1b))
* **openhands:** restart the launcher once when its agent server never comes up ([#4132](https://github.com/dryvist/ansible-proxmox-apps/issues/4132)) ([51a1efa](https://github.com/dryvist/ansible-proxmox-apps/commit/51a1efa0623e7dd6663ee92a083fbdbbb04a5104))

## [5.93.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.92.5...v5.93.0) (2026-11-28)


### Features

* **raw_cache:** cache Node.js release archives ([#4126](https://github.com/dryvist/ansible-proxmox-apps/issues/4126)) ([19012f0](https://github.com/dryvist/ansible-proxmox-apps/commit/19012f092a8dbd5e48047223b605c0a2f1dece2a))


### Bug Fixes

* **apt:** never send apt to the open web when no cache answers ([#4125](https://github.com/dryvist/ansible-proxmox-apps/issues/4125)) ([cca11d9](https://github.com/dryvist/ansible-proxmox-apps/commit/cca11d9e8fc64a845d3828e8f34e92844c95d038))
* **openhands:** read the prompt catalog through the raw cache ([#4127](https://github.com/dryvist/ansible-proxmox-apps/issues/4127)) ([15aa088](https://github.com/dryvist/ansible-proxmox-apps/commit/15aa08838d9536b40723692ee0c0bb28801c7aca))

## [5.92.5](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.92.4...v5.92.5) (2026-11-28)


### Bug Fixes

* **openhands:** move to the Agent Canvas 1.46.0 release set ([#4122](https://github.com/dryvist/ansible-proxmox-apps/issues/4122)) ([9572bbc](https://github.com/dryvist/ansible-proxmox-apps/commit/9572bbc0d663c7c3885e3f78979a38e7ee35eefa))
* **openhands:** run the launcher uvx services from the PyPI and Python caches ([#4121](https://github.com/dryvist/ansible-proxmox-apps/issues/4121)) ([e86bd80](https://github.com/dryvist/ansible-proxmox-apps/commit/e86bd8022817782dbafe4990228ac2601f4ee620))
* **openhands:** run the launcher's uvx services from the PyPI and Python caches ([e86bd80](https://github.com/dryvist/ansible-proxmox-apps/commit/e86bd8022817782dbafe4990228ac2601f4ee620))
* **openhands:** show the launcher journal when the automation load fails ([#4119](https://github.com/dryvist/ansible-proxmox-apps/issues/4119)) ([8a5486e](https://github.com/dryvist/ansible-proxmox-apps/commit/8a5486ed52f6c42896cb87a188596fcb520d57ae))
* **openhands:** show the launcher's journal when the automation load fails ([8a5486e](https://github.com/dryvist/ansible-proxmox-apps/commit/8a5486ed52f6c42896cb87a188596fcb520d57ae))

## [5.92.4](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.92.3...v5.92.4) (2026-11-28)


### Bug Fixes

* **openhands:** wait for the agent server before listing profiles ([#4117](https://github.com/dryvist/ansible-proxmox-apps/issues/4117)) ([72e154d](https://github.com/dryvist/ansible-proxmox-apps/commit/72e154d354b491086429342a5825ed9c65b4a683))

## [5.92.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.92.2...v5.92.3) (2026-11-28)


### Bug Fixes

* **openhands:** let the service user reach its home on the Docker data disk ([#4114](https://github.com/dryvist/ansible-proxmox-apps/issues/4114)) ([3cc8e62](https://github.com/dryvist/ansible-proxmox-apps/commit/3cc8e621f046555e1da979a5a0faaddcb449ed04))
* **openhands:** wait longer for the launcher and show its journal on failure ([#4111](https://github.com/dryvist/ansible-proxmox-apps/issues/4111)) ([2334e1e](https://github.com/dryvist/ansible-proxmox-apps/commit/2334e1e6735c7b3cb0777f680dc5cb9716c7a0c7))

## [5.92.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.92.1...v5.92.2) (2026-11-28)


### Bug Fixes

* **openhands:** give the services install a longer uv HTTP timeout ([#4110](https://github.com/dryvist/ansible-proxmox-apps/issues/4110)) ([0518efe](https://github.com/dryvist/ansible-proxmox-apps/commit/0518efe3e0aff43387ee227cdca242945c43b8c7))

## [5.92.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.92.0...v5.92.1) (2026-11-28)


### Bug Fixes

* **vikunja:** reconcile each board project through the owner session that manages it ([#4105](https://github.com/dryvist/ansible-proxmox-apps/issues/4105)) ([383d44c](https://github.com/dryvist/ansible-proxmox-apps/commit/383d44cc28e51c943018235d49c81520dc14a25b))

## [5.92.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.91.5...v5.92.0) (2026-11-28)


### Features

* **zammad:** declare an Acceptance group for evaluation runs ([#4098](https://github.com/dryvist/ansible-proxmox-apps/issues/4098)) ([7770fd3](https://github.com/dryvist/ansible-proxmox-apps/commit/7770fd32956cbfc633bc4be9472a80c9a9099f80))

## [5.91.5](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.91.4...v5.91.5) (2026-11-28)


### Bug Fixes

* **vikunja:** resolve the outside-project list of the role share check in its own task ([#4099](https://github.com/dryvist/ansible-proxmox-apps/issues/4099)) ([c416648](https://github.com/dryvist/ansible-proxmox-apps/commit/c416648b8131f863bcf23b498227c1d219745a88))

## [5.91.4](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.91.3...v5.91.4) (2026-11-28)


### Bug Fixes

* **youtrack:** use collection release v0.7.1 ([#4095](https://github.com/dryvist/ansible-proxmox-apps/issues/4095)) ([ab345a7](https://github.com/dryvist/ansible-proxmox-apps/commit/ab345a752638b65d7768e0e577b724a2afdb8ca4))

## [5.91.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.91.2...v5.91.3) (2026-11-28)


### Bug Fixes

* **vikunja:** retry a sign-in the per-minute limit refused ([#4091](https://github.com/dryvist/ansible-proxmox-apps/issues/4091)) ([b000b90](https://github.com/dryvist/ansible-proxmox-apps/commit/b000b9050c94dacb99b2eb90be3b8c4483a2b62e))

## [5.91.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.91.1...v5.91.2) (2026-11-28)


### Bug Fixes

* **zammad:** read the triage and clerk service values from the app document ([#4087](https://github.com/dryvist/ansible-proxmox-apps/issues/4087)) ([3380592](https://github.com/dryvist/ansible-proxmox-apps/commit/3380592984a50ef4a891468b0fc72ce595a0d682))

## [5.91.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.91.0...v5.91.1) (2026-11-28)


### Bug Fixes

* **vikunja:** build the project catalog once, before both share reconcilers ([#4084](https://github.com/dryvist/ansible-proxmox-apps/issues/4084)) ([e8c15cf](https://github.com/dryvist/ansible-proxmox-apps/commit/e8c15cf47c107aed838a1a67a8883cab44aba1fd))

## [5.91.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.90.0...v5.91.0) (2026-11-28)


### Features

* **vikunja:** enable the eleven agent roles ([#4079](https://github.com/dryvist/ansible-proxmox-apps/issues/4079)) ([9110cb3](https://github.com/dryvist/ansible-proxmox-apps/commit/9110cb38123e4350c564742984502857e4962e73))

## [5.90.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.89.0...v5.90.0) (2026-11-28)


### Features

* **vikunja:** feed task change events to a capped HTTP source of the stream role ([#4077](https://github.com/dryvist/ansible-proxmox-apps/issues/4077)) ([9f13ca3](https://github.com/dryvist/ansible-proxmox-apps/commit/9f13ca361f5584a9f991dbf0647ee970a4dba243))

## [5.89.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.88.1...v5.89.0) (2026-11-28)


### Features

* **vikunja:** share each role's projects with its bot by a per-project right map ([#4073](https://github.com/dryvist/ansible-proxmox-apps/issues/4073)) ([657366c](https://github.com/dryvist/ansible-proxmox-apps/commit/657366c3c7c212437a055bd0933f34cea299e435))


### Bug Fixes

* **openhands:** install through the PyPI cache simple index path ([#4074](https://github.com/dryvist/ansible-proxmox-apps/issues/4074)) ([e0c17d8](https://github.com/dryvist/ansible-proxmox-apps/commit/e0c17d8fd544274796294a28e647d4e6e0aab4d7))
* **openhands:** install through the PyPI cache's simple index path ([e0c17d8](https://github.com/dryvist/ansible-proxmox-apps/commit/e0c17d8fd544274796294a28e647d4e6e0aab4d7))

## [5.88.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.88.0...v5.88.1) (2026-11-28)


### Bug Fixes

* **openhands:** trust the PyPI cache host when installing uv ([#4068](https://github.com/dryvist/ansible-proxmox-apps/issues/4068)) ([ec6ba15](https://github.com/dryvist/ansible-proxmox-apps/commit/ec6ba1544c4c41f7d8db064b9e1a95e5c3cbb15f))

## [5.88.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.87.0...v5.88.0) (2026-11-28)


### Features

* **openhands:** enable the Canvas automations on the OpenHands host ([#4064](https://github.com/dryvist/ansible-proxmox-apps/issues/4064)) ([7b6f0d2](https://github.com/dryvist/ansible-proxmox-apps/commit/7b6f0d28e7701ea37f112c2cdfb0ba7b68273ea9))
* **youtrack:** publish the agent tier value from the YouTrack play ([#4060](https://github.com/dryvist/ansible-proxmox-apps/issues/4060)) ([d955510](https://github.com/dryvist/ansible-proxmox-apps/commit/d955510db110dff1a8a10a92b08ed790acd05f81))

## [5.87.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.86.0...v5.87.0) (2026-11-28)


### Features

* **vikunja:** declare one bot user per calling role and verify each role's token ([#4058](https://github.com/dryvist/ansible-proxmox-apps/issues/4058)) ([7f58e8b](https://github.com/dryvist/ansible-proxmox-apps/commit/7f58e8b0584fa38b1bffe5718515831d4ba63012))

## [5.86.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.85.0...v5.86.0) (2026-11-28)


### Features

* **openhands:** load scheduled automations with the CI-fix automations ([#4052](https://github.com/dryvist/ansible-proxmox-apps/issues/4052)) ([6485d88](https://github.com/dryvist/ansible-proxmox-apps/commit/6485d88de310f41b186c8e0256f57bd395a86e79))

## [5.85.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.84.1...v5.85.0) (2026-11-28)


### Features

* **vikunja:** declare tracker labels and kanban buckets ([#4054](https://github.com/dryvist/ansible-proxmox-apps/issues/4054)) ([85ddd87](https://github.com/dryvist/ansible-proxmox-apps/commit/85ddd87f2f2a6dab9e47b548fb048c05429cf2c4))

## [5.84.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.84.0...v5.84.1) (2026-11-28)


### Bug Fixes

* **openhands:** default the Canvas model to the medium capability ([#4051](https://github.com/dryvist/ansible-proxmox-apps/issues/4051)) ([d882af3](https://github.com/dryvist/ansible-proxmox-apps/commit/d882af3d08fab8b96c6acbe25006610c9a16c56a))

## [5.84.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.83.2...v5.84.0) (2026-11-27)


### Features

* **agent:** opencode-qwen run j-1310ace555eb67eb ([9f9c6da](https://github.com/dryvist/ansible-proxmox-apps/commit/9f9c6da55c9e48a9fcdfbdf74d98bc24d68eb9cf))
* **agent:** zcode run j-5c952065200a0b21 ([4d5e441](https://github.com/dryvist/ansible-proxmox-apps/commit/4d5e4417874be5d04a6fc8717501358d64132403))
* **grafana_stack:** add an optional read-only metrics reader to vmauth ([#4042](https://github.com/dryvist/ansible-proxmox-apps/issues/4042)) ([9ddabe8](https://github.com/dryvist/ansible-proxmox-apps/commit/9ddabe8d29e2e063ceeee66f5ccc212dc04c86c7))
* **grafana_stack:** alert on Hermes gateway and cron scheduler health ([#4025](https://github.com/dryvist/ansible-proxmox-apps/issues/4025)) ([2b50f30](https://github.com/dryvist/ansible-proxmox-apps/commit/2b50f308057af0ccb5cdf25d00b67aba8742ec0f))
* **object_storage:** expire current versions per prefix and the Langfuse event prefix ([#4022](https://github.com/dryvist/ansible-proxmox-apps/issues/4022)) ([c034479](https://github.com/dryvist/ansible-proxmox-apps/commit/c034479c746b6f6cb2eca55bc62ac19d9eeca01f))
* **object_storage:** per-bucket lifecycle opt-out and raw event archive bucket ([#4036](https://github.com/dryvist/ansible-proxmox-apps/issues/4036)) ([c0c076c](https://github.com/dryvist/ansible-proxmox-apps/commit/c0c076cbcb4db96e444007e1c5accbcef025c2fb))
* **observability:** 60-second collection baseline for Prometheus and UniFi Telegraf ([#4039](https://github.com/dryvist/ansible-proxmox-apps/issues/4039)) ([ae2c47d](https://github.com/dryvist/ansible-proxmox-apps/commit/ae2c47dfbca95d8fa0a7ba845ee4f5aed751d57b))
* **observability:** 60-second collection baseline for Prometheus and UniFi Telegraf ([#4040](https://github.com/dryvist/ansible-proxmox-apps/issues/4040)) ([9f9c6da](https://github.com/dryvist/ansible-proxmox-apps/commit/9f9c6da55c9e48a9fcdfbdf74d98bc24d68eb9cf))
* **prometheus_stack:** 60 s collection baseline with per-job exceptions ([#4033](https://github.com/dryvist/ansible-proxmox-apps/issues/4033)) ([c9253eb](https://github.com/dryvist/ansible-proxmox-apps/commit/c9253eb0e6b3cd7acf06a28e78d5aabebdd23dfd))
* **vikunja:** add a dedicated vikunja-clerk agent token tier ([#4041](https://github.com/dryvist/ansible-proxmox-apps/issues/4041)) ([3373670](https://github.com/dryvist/ansible-proxmox-apps/commit/3373670ee0ae779ad9555f12397714447875607e))
* **youtrack:** publish the agent-tier token to the secret store ([#4016](https://github.com/dryvist/ansible-proxmox-apps/issues/4016)) ([1f9fc98](https://github.com/dryvist/ansible-proxmox-apps/commit/1f9fc98c9165d246492a045f5202da178bca6e48))


### Bug Fixes

* **cribl_stream:** attribute each Hermes cron run outcome to its profile ([#4027](https://github.com/dryvist/ansible-proxmox-apps/issues/4027)) ([251ed86](https://github.com/dryvist/ansible-proxmox-apps/commit/251ed863a429a51c0bda9d3955e04fca6a918452))
* **cribl_stream:** count every failed Hermes cron run as a failed outcome ([#4024](https://github.com/dryvist/ansible-proxmox-apps/issues/4024)) ([30e813f](https://github.com/dryvist/ansible-proxmox-apps/commit/30e813fc2203689511a6c0d475008e51b08e77fc))
* **cribl_stream:** sample the MLX pack leg to Splunk to one Edge poll per minute ([#4019](https://github.com/dryvist/ansible-proxmox-apps/issues/4019)) ([6c758c6](https://github.com/dryvist/ansible-proxmox-apps/commit/6c758c6b1d29a99dad433bf26b0982883cb6b97d))
* **cribl_stream:** sample the raw mlx:metrics Splunk copy to one memory event per minute ([#4017](https://github.com/dryvist/ansible-proxmox-apps/issues/4017)) ([f756a76](https://github.com/dryvist/ansible-proxmox-apps/commit/f756a766754a90cdb869118cb10b0971bb9fb0fb))
* **cribl_stream:** sample traefik 2xx/3xx access lines to 1 in 10 on the Splunk leg ([#4018](https://github.com/dryvist/ansible-proxmox-apps/issues/4018)) ([9b87f19](https://github.com/dryvist/ansible-proxmox-apps/commit/9b87f197ddc2655922aa145a24c1ed8dedd44c42))
* **cribl_stream:** send Splunk only the metric names its searches read ([#4013](https://github.com/dryvist/ansible-proxmox-apps/issues/4013)) ([d510804](https://github.com/dryvist/ansible-proxmox-apps/commit/d51080403424d41eef274cdf77e7da34defae0e2))
* **cribl_stream:** send Splunk only the node_exporter series it searches ([#4012](https://github.com/dryvist/ansible-proxmox-apps/issues/4012)) ([ea8f42d](https://github.com/dryvist/ansible-proxmox-apps/commit/ea8f42d81ca5ed77b27ec89b09523151222e5927))
* **cribl_stream:** test the metric name in _metric on the Splunk metrics leg ([#4015](https://github.com/dryvist/ansible-proxmox-apps/issues/4015)) ([3aacecd](https://github.com/dryvist/ansible-proxmox-apps/commit/3aacecdb9c5a9abcc25a4ea289dfc2be1a3a34dd))
* **cribl_stream:** thin the raw MLX, UniFi and span legs to Splunk ([#4014](https://github.com/dryvist/ansible-proxmox-apps/issues/4014)) ([6e250be](https://github.com/dryvist/ansible-proxmox-apps/commit/6e250be4e520d0a18a87832b58619edac886a3dd))
* **deps:** update jpe-ansible/homelab-contracts to v5.79.2 ([#4037](https://github.com/dryvist/ansible-proxmox-apps/issues/4037)) ([610ffdd](https://github.com/dryvist/ansible-proxmox-apps/commit/610ffdd778e6511f3c8edc7a9928de5d4555b185))
* **grafana_stack:** poll the stack restart instead of blocking past task_timeout ([#4032](https://github.com/dryvist/ansible-proxmox-apps/issues/4032)) ([27bf909](https://github.com/dryvist/ansible-proxmox-apps/commit/27bf909751b772e7e0c93873a117e05c4bb5b209))
* **grafana:** leave quota-bound replica mounts out of the disk-usage rules ([#4020](https://github.com/dryvist/ansible-proxmox-apps/issues/4020)) ([2dd3ca7](https://github.com/dryvist/ansible-proxmox-apps/commit/2dd3ca70bd20354c3e637f51302405398d14da92))
* **inventory:** enable the Nautobot inventory plugin in ansible.cfg ([#4030](https://github.com/dryvist/ansible-proxmox-apps/issues/4030)) ([d72c3f0](https://github.com/dryvist/ansible-proxmox-apps/commit/d72c3f0de7b0093385876c0d0cb05a94dc82094e))
* **object_storage:** let the store's own play run when the published inventory cannot be fetched ([#4028](https://github.com/dryvist/ansible-proxmox-apps/issues/4028)) ([d61095b](https://github.com/dryvist/ansible-proxmox-apps/commit/d61095bf1d640b5f0efc4a9966ffd7162a9b6db8))
* reach Splunk Web and the management API through the TLS proxy ([#4038](https://github.com/dryvist/ansible-proxmox-apps/issues/4038)) ([6273d0b](https://github.com/dryvist/ansible-proxmox-apps/commit/6273d0bdfe7fb7c9fab220803a4a8cc4b3804d3a))
* **status_stack:** render accepted status codes as code ranges ([#4043](https://github.com/dryvist/ansible-proxmox-apps/issues/4043)) ([07e4f57](https://github.com/dryvist/ansible-proxmox-apps/commit/07e4f57cb4710d1cdd12e1bd877a624aac1b4905))
* **status-post:** post once a day over 24 h windows, lanes in one post only ([#4009](https://github.com/dryvist/ansible-proxmox-apps/issues/4009)) ([dd57aac](https://github.com/dryvist/ansible-proxmox-apps/commit/dd57aac8d965ae29dbc593d2f78e2756313b9022))
* **tests:** reach Splunk HEC through its proxied name ([#4046](https://github.com/dryvist/ansible-proxmox-apps/issues/4046)) ([4d5e441](https://github.com/dryvist/ansible-proxmox-apps/commit/4d5e4417874be5d04a6fc8717501358d64132403))
* **vikunja:** keep a tier's allowlisted project shares during the reconcile ([#4045](https://github.com/dryvist/ansible-proxmox-apps/issues/4045)) ([dcda6f7](https://github.com/dryvist/ansible-proxmox-apps/commit/dcda6f74f7d8de59252dd526cdf112353b5782a3))


### Performance

* **vikunja:** read tier permissions and tier values from the controller ([#4048](https://github.com/dryvist/ansible-proxmox-apps/issues/4048)) ([182ff02](https://github.com/dryvist/ansible-proxmox-apps/commit/182ff02e93294611379bdf8617a174f3db9c8f06))

## [5.83.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.83.1...v5.83.2) (2026-11-24)


### Bug Fixes

* **vikunja:** fail the webhook readback assert cleanly when no webhook matches ([#4003](https://github.com/dryvist/ansible-proxmox-apps/issues/4003)) ([2d9a1f7](https://github.com/dryvist/ansible-proxmox-apps/commit/2d9a1f70242efee3cdeb9f66dfde5ce944ab9dff))

## [5.83.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.83.0...v5.83.1) (2026-11-23)


### Bug Fixes

* **grafana:** route critical alerts to their channel and bound repeats per issue ([#4005](https://github.com/dryvist/ansible-proxmox-apps/issues/4005)) ([b4b3c44](https://github.com/dryvist/ansible-proxmox-apps/commit/b4b3c445c858a51bdc54269e732a5f11ba19b016))

## [5.83.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.82.0...v5.83.0) (2026-11-23)


### Features

* **postgres:** run the pgBackRest exporter and scrape it ([#3931](https://github.com/dryvist/ansible-proxmox-apps/issues/3931)) ([08b0d7e](https://github.com/dryvist/ansible-proxmox-apps/commit/08b0d7e3f2bd71a33d507d3dd7bf477c30b37511))

## [5.82.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.81.0...v5.82.0) (2026-11-23)


### Features

* **github_runner:** general pools for extra organizations ([#3995](https://github.com/dryvist/ansible-proxmox-apps/issues/3995)) ([2eb868f](https://github.com/dryvist/ansible-proxmox-apps/commit/2eb868f799cfadce80ea485915081d72cdbb0613))


### Bug Fixes

* **vikunja:** read share for the read-only service account on every owned project ([#3994](https://github.com/dryvist/ansible-proxmox-apps/issues/3994)) ([fe83991](https://github.com/dryvist/ansible-proxmox-apps/commit/fe83991af6acaa42a5889ccacda66b284b832a1d))

## [5.81.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.80.0...v5.81.0) (2026-11-23)


### Features

* **roles:** add UniFi Insights role, inventory group, Cribl feed ([#3753](https://github.com/dryvist/ansible-proxmox-apps/issues/3753)) ([444aaae](https://github.com/dryvist/ansible-proxmox-apps/commit/444aaae505f317980e0c97890c46f0dfd95ed647))

## [5.80.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.79.1...v5.80.0) (2026-11-23)


### Features

* **zammad:** zammad-triage and zammad-clerk service users and tokens ([#3932](https://github.com/dryvist/ansible-proxmox-apps/issues/3932)) ([8853996](https://github.com/dryvist/ansible-proxmox-apps/commit/8853996fde4929ae7906bc884770d1efbabbf3d1))

## [5.79.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.79.0...v5.79.1) (2026-11-23)


### Bug Fixes

* **glance:** pin the published v0.8.8 release checksum ([#3986](https://github.com/dryvist/ansible-proxmox-apps/issues/3986)) ([16d897e](https://github.com/dryvist/ansible-proxmox-apps/commit/16d897e2b67d126dcd7e8c7bb4a8324065557d3b))
* **vikunja:** log in again before later token uses in the tier reconcile ([#3987](https://github.com/dryvist/ansible-proxmox-apps/issues/3987)) ([cf79086](https://github.com/dryvist/ansible-proxmox-apps/commit/cf79086bb49c99cb63c730cc269b5509182709a3))

## [5.79.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.78.0...v5.79.0) (2026-11-23)


### Features

* track ansible-secrets-management at its develop branch ([#3982](https://github.com/dryvist/ansible-proxmox-apps/issues/3982)) ([59b71e2](https://github.com/dryvist/ansible-proxmox-apps/commit/59b71e2c89f8ab79addee88142f79cc2a94832cc))

## [5.78.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.77.1...v5.78.0) (2026-11-23)


### Features

* **glance:** show Mac and per-model memory, and fetch the llama.cpp dashboard ([#3979](https://github.com/dryvist/ansible-proxmox-apps/issues/3979)) ([a0ef2e2](https://github.com/dryvist/ansible-proxmox-apps/commit/a0ef2e2f1757a2fed220e6d598a29462b9f08ee3))

## [5.77.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.77.0...v5.77.1) (2026-11-22)


### Bug Fixes

* **ci:** follow the v2 line for the CI fix workflow ([#3973](https://github.com/dryvist/ansible-proxmox-apps/issues/3973)) ([c0cd9bd](https://github.com/dryvist/ansible-proxmox-apps/commit/c0cd9bd0548aa06fe2afb88fcf3b9079fa47fde7))

## [5.77.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.76.4...v5.77.0) (2026-11-22)


### Features

* **prometheus_stack:** fetch sql_exporter collectors from their repository ([#3972](https://github.com/dryvist/ansible-proxmox-apps/issues/3972)) ([1799963](https://github.com/dryvist/ansible-proxmox-apps/commit/179996315235758e1d77ac633cfcf14e5af67f3a))

## [5.76.4](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.76.3...v5.76.4) (2026-11-22)


### Bug Fixes

* **ci:** run the AI merge gate on the canonical pull request event types ([#3969](https://github.com/dryvist/ansible-proxmox-apps/issues/3969)) ([3d4c997](https://github.com/dryvist/ansible-proxmox-apps/commit/3d4c9971f325970743365d726574cd6b813e7464))

## [5.76.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.76.2...v5.76.3) (2026-11-22)


### Bug Fixes

* **openbao:** keep the workflow-dispatch settings in the platform env prefetch ([#3965](https://github.com/dryvist/ansible-proxmox-apps/issues/3965)) ([6d03ed9](https://github.com/dryvist/ansible-proxmox-apps/commit/6d03ed9abafdd6f0c5328fa30b841359090985f6))

## [5.76.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.76.1...v5.76.2) (2026-11-22)


### Bug Fixes

* **ci:** align the AI Merge Gate caller with the canonical caller ([#3960](https://github.com/dryvist/ansible-proxmox-apps/issues/3960)) ([363d3a2](https://github.com/dryvist/ansible-proxmox-apps/commit/363d3a25efb6d777baada13ca3f2dac4f75f4945))
* **ci:** grant the AI Merge Gate caller the permissions its reusable workflow requests ([363d3a2](https://github.com/dryvist/ansible-proxmox-apps/commit/363d3a25efb6d777baada13ca3f2dac4f75f4945))

## [5.76.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.76.0...v5.76.1) (2026-11-22)


### Bug Fixes

* **agent_sandbox:** pin the sandbox image to the current build ([#3956](https://github.com/dryvist/ansible-proxmox-apps/issues/3956)) ([91a19fd](https://github.com/dryvist/ansible-proxmox-apps/commit/91a19fdb17b69dd45ea55c5146c995d073a78543))

## [5.76.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.75.2...v5.76.0) (2026-11-22)


### Features

* **proxmox_backup_server:** verify each new snapshot when its backup ends ([#3953](https://github.com/dryvist/ansible-proxmox-apps/issues/3953)) ([18c93d8](https://github.com/dryvist/ansible-proxmox-apps/commit/18c93d80c37a67874867dcc896e64f46a96458fc))

## [5.75.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.75.1...v5.75.2) (2026-11-22)


### Bug Fixes

* **site:** publish the workstation connection profile only from its dedicated playbook ([#3950](https://github.com/dryvist/ansible-proxmox-apps/issues/3950)) ([f2248f5](https://github.com/dryvist/ansible-proxmox-apps/commit/f2248f51da2acb733b548a7ae41ee8f577e33eda))

## [5.75.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.75.0...v5.75.1) (2026-11-22)


### Bug Fixes

* **agent_sandbox:** keep a job with a published PR succeeded when the bundle export fails ([#3947](https://github.com/dryvist/ansible-proxmox-apps/issues/3947)) ([91f2c61](https://github.com/dryvist/ansible-proxmox-apps/commit/91f2c6145d60f3873eb392cdb7f4ab337e623d5b))

## [5.75.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.74.0...v5.75.0) (2026-11-22)


### Features

* **grafana_stack:** provision the Postgres resilience alert rules ([#3944](https://github.com/dryvist/ansible-proxmox-apps/issues/3944)) ([aa5d4e9](https://github.com/dryvist/ansible-proxmox-apps/commit/aa5d4e9fe2cd0281150e3e9fef5dfe4249c9a6d1))

## [5.74.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.73.1...v5.74.0) (2026-11-22)


### Features

* **postgres:** restart the cluster service on failure and export systemd unit state ([#3939](https://github.com/dryvist/ansible-proxmox-apps/issues/3939)) ([1a98d5c](https://github.com/dryvist/ansible-proxmox-apps/commit/1a98d5c5dbb02406c4cd66b4375eaf5eb7e7a470))

## [5.73.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.73.0...v5.73.1) (2026-11-22)


### Bug Fixes

* **github_runner:** poll the data filesystem format past the task timeout ([#3936](https://github.com/dryvist/ansible-proxmox-apps/issues/3936)) ([9ad56c3](https://github.com/dryvist/ansible-proxmox-apps/commit/9ad56c333f5689dec55f1298b45512831503e617))

## [5.73.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.72.2...v5.73.0) (2026-11-21)


### Features

* **github_runner:** remove named containers and prove review runner labels ([#3928](https://github.com/dryvist/ansible-proxmox-apps/issues/3928)) ([0634d6d](https://github.com/dryvist/ansible-proxmox-apps/commit/0634d6d5ce2e8ae06a255d2fc4dfdff8679c182e))

## [5.72.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.72.1...v5.72.2) (2026-11-21)


### Bug Fixes

* **github_runner:** report every container audit finding before asserting ([#3924](https://github.com/dryvist/ansible-proxmox-apps/issues/3924)) ([20e533a](https://github.com/dryvist/ansible-proxmox-apps/commit/20e533a7b30f6e9b5c12774b1f6fae5d0e2b6f42))

## [5.72.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.72.0...v5.72.1) (2026-11-21)


### Bug Fixes

* **github_runner:** grow the Docker data filesystem onto an enlarged disk ([#3921](https://github.com/dryvist/ansible-proxmox-apps/issues/3921)) ([e202cde](https://github.com/dryvist/ansible-proxmox-apps/commit/e202cdef13456ff7d4ad0f68f9de9af1bfb98e33))

## [5.72.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.71.2...v5.72.0) (2026-11-21)


### Features

* **github_runner:** add runner_prune_now and runner_container_audit tag paths ([#3917](https://github.com/dryvist/ansible-proxmox-apps/issues/3917)) ([53ae004](https://github.com/dryvist/ansible-proxmox-apps/commit/53ae004bcd963d1edd8a8156506c48e5607a3046))

## [5.71.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.71.1...v5.71.2) (2026-11-21)


### Bug Fixes

* **github_runner:** register review slots with only their own labels ([#3914](https://github.com/dryvist/ansible-proxmox-apps/issues/3914)) ([327e815](https://github.com/dryvist/ansible-proxmox-apps/commit/327e815b8041d302d9c7def3daf8e6dde1392d38))

## [5.71.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.71.0...v5.71.1) (2026-11-21)


### Bug Fixes

* **github_runner:** mount nothing from the host on review slots ([#3909](https://github.com/dryvist/ansible-proxmox-apps/issues/3909)) ([6fbe2a9](https://github.com/dryvist/ansible-proxmox-apps/commit/6fbe2a93597d13648514f4e3d42f16dc445dbde5))

## [5.71.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.70.3...v5.71.0) (2026-11-21)


### Features

* **vikunja:** exact project shares for the clerk service user through a share-only tier ([#3908](https://github.com/dryvist/ansible-proxmox-apps/issues/3908)) ([4bededc](https://github.com/dryvist/ansible-proxmox-apps/commit/4bededc7be5108751463e0ac671c46a27ecb636b))

## [5.70.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.70.2...v5.70.3) (2026-11-21)


### Bug Fixes

* **cribl_stream:** publish one Hermes cron outcome per run with its profile ([#3897](https://github.com/dryvist/ansible-proxmox-apps/issues/3897)) ([7ce9d83](https://github.com/dryvist/ansible-proxmox-apps/commit/7ce9d83dda12b529385cbbde61229783b193c226))

## [5.70.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.70.1...v5.70.2) (2026-11-21)


### Bug Fixes

* **site:** keep OPENBAO_GITHUB_PR_RECONCILE_CALLER_OWNERS from the env document ([#3899](https://github.com/dryvist/ansible-proxmox-apps/issues/3899)) ([b9c08af](https://github.com/dryvist/ansible-proxmox-apps/commit/b9c08afa6638020e916f589e1a15c257e457bfa1))

## [5.70.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.70.0...v5.70.1) (2026-11-21)


### Bug Fixes

* **openbao:** keep the enterprise id and Hermes author repo keys in the platform env doc ([#3802](https://github.com/dryvist/ansible-proxmox-apps/issues/3802)) ([aec9c4c](https://github.com/dryvist/ansible-proxmox-apps/commit/aec9c4ce1a4dd14ada2497b8c84b043951c48fd6))

## [5.70.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.69.0...v5.70.0) (2026-11-21)


### Features

* **vikunja:** read the task webhook secret from the apps domain ([#3886](https://github.com/dryvist/ansible-proxmox-apps/issues/3886)) ([02b210d](https://github.com/dryvist/ansible-proxmox-apps/commit/02b210d23626218bb42c88b64754d13e08daca8e))

## [5.69.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.68.0...v5.69.0) (2026-11-21)


### Features

* **vikunja:** declare signed project webhooks ([#3883](https://github.com/dryvist/ansible-proxmox-apps/issues/3883)) ([72abb88](https://github.com/dryvist/ansible-proxmox-apps/commit/72abb88a873c517e0a7fa2f2ac8103acd16ea359))

## [5.68.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.67.2...v5.68.0) (2026-11-20)


### Features

* **agent_sandbox:** deny task-tracker hosts at the egress proxy ([#3256](https://github.com/dryvist/ansible-proxmox-apps/issues/3256)) ([434a1be](https://github.com/dryvist/ansible-proxmox-apps/commit/434a1bec9dd170fbd159a9277c79ec6d389d21ba))
* **agent_sandbox:** export local job patches with opt-in publishing ([#3342](https://github.com/dryvist/ansible-proxmox-apps/issues/3342)) ([9787ef6](https://github.com/dryvist/ansible-proxmox-apps/commit/9787ef62bc63552c869398d7e34324a9ab9ac8f7))
* **agent_sandbox:** move to nix-agent-sandbox 1.18.0 and pass the opencode-local limits ([#3536](https://github.com/dryvist/ansible-proxmox-apps/issues/3536)) ([fb2b2a2](https://github.com/dryvist/ansible-proxmox-apps/commit/fb2b2a2620ac4af9984c1ce0d2da51c6801a9719))
* **agent_sandbox:** move to nix-agent-sandbox 1.19.2 ([#3561](https://github.com/dryvist/ansible-proxmox-apps/issues/3561)) ([730adf6](https://github.com/dryvist/ansible-proxmox-apps/commit/730adf6dde4d6b1ee6fb254df88a84895000b19b))
* **agent_sandbox:** move to nix-agent-sandbox 1.22.0 ([#3654](https://github.com/dryvist/ansible-proxmox-apps/issues/3654)) ([b84b922](https://github.com/dryvist/ansible-proxmox-apps/commit/b84b922648e7392ea574107f4145a4d3db1b77d4))
* **agent_sandbox:** move to nix-agent-sandbox 1.23.0 ([#3668](https://github.com/dryvist/ansible-proxmox-apps/issues/3668)) ([e6621c6](https://github.com/dryvist/ansible-proxmox-apps/commit/e6621c615bebca9a1182a79061947768d6186ab0))
* **agent_sandbox:** opt-in proxy path for default-bridge containers ([#3450](https://github.com/dryvist/ansible-proxmox-apps/issues/3450)) ([f8814fe](https://github.com/dryvist/ansible-proxmox-apps/commit/f8814fea52de8e802e90848956b4470acc132c11))
* **agent-sandbox:** enable live CI resolver with tier inputs ([#3343](https://github.com/dryvist/ansible-proxmox-apps/issues/3343)) ([c32d483](https://github.com/dryvist/ansible-proxmox-apps/commit/c32d4836c76960444e7ffe9d09142e0512a5dfee))
* **agent-sandbox:** supply the dispatcher repository owner allowlist ([#3702](https://github.com/dryvist/ansible-proxmox-apps/issues/3702)) ([792faad](https://github.com/dryvist/ansible-proxmox-apps/commit/792faad952e974ba12e5ac9885b9bd0f83fd7c46))
* **agent:** autonomous opencode-local run j-3e12e6443b917d1d ([#3746](https://github.com/dryvist/ansible-proxmox-apps/issues/3746)) ([5b6b4f7](https://github.com/dryvist/ansible-proxmox-apps/commit/5b6b4f7b1717832632a164fd4b9fe8fb618432e8))
* **agent:** autonomous opencode-local run j-445128b0f9421751 ([#3747](https://github.com/dryvist/ansible-proxmox-apps/issues/3747)) ([97a2433](https://github.com/dryvist/ansible-proxmox-apps/commit/97a2433f112cf94af0e5c25832a37cccbfd1d43e))
* **agent:** autonomous opencode-local run j-55c0a2b87ca1b5c8 ([#3543](https://github.com/dryvist/ansible-proxmox-apps/issues/3543)) ([4cfc9eb](https://github.com/dryvist/ansible-proxmox-apps/commit/4cfc9ebdd825c752718af666b46efb7545676524))
* **agent:** autonomous opencode-local run j-681e3d16ccf420af ([#3545](https://github.com/dryvist/ansible-proxmox-apps/issues/3545)) ([9e486bd](https://github.com/dryvist/ansible-proxmox-apps/commit/9e486bdcdb76c5c0d25072685a5ddb73e2517bd1))
* **agent:** autonomous opencode-local run j-dcafeb02718407f0 ([#3749](https://github.com/dryvist/ansible-proxmox-apps/issues/3749)) ([d2664d1](https://github.com/dryvist/ansible-proxmox-apps/commit/d2664d174e7a4187b2d64229829468d11b17a98f))
* **agent:** autonomous zcode run j-3b1cdae08d9a2849 ([#3290](https://github.com/dryvist/ansible-proxmox-apps/issues/3290)) ([3c216b5](https://github.com/dryvist/ansible-proxmox-apps/commit/3c216b56a3dd4ba4fefd74ab1f049507b11c4abc))
* **agent:** autonomous zcode run j-94a78340bb65e879 ([#3540](https://github.com/dryvist/ansible-proxmox-apps/issues/3540)) ([8d70406](https://github.com/dryvist/ansible-proxmox-apps/commit/8d70406c4e07fa19372a6439f8cafdff56bd7e66))
* **agent:** autonomous zcode run j-97296147d77caaa2 ([#3547](https://github.com/dryvist/ansible-proxmox-apps/issues/3547)) ([0f61191](https://github.com/dryvist/ansible-proxmox-apps/commit/0f61191c3cb23cec4cae519ede9a95b944e593f2))
* **agent:** autonomous zcode run j-ff1afbe83433455a ([#3251](https://github.com/dryvist/ansible-proxmox-apps/issues/3251)) ([d51da82](https://github.com/dryvist/ansible-proxmox-apps/commit/d51da827c9bcf56ebff65318957adb457808f962))
* **agent:** opencode-local run j-3e12e6443b917d1d ([5b6b4f7](https://github.com/dryvist/ansible-proxmox-apps/commit/5b6b4f7b1717832632a164fd4b9fe8fb618432e8))
* **agent:** opencode-local run j-445128b0f9421751 ([97a2433](https://github.com/dryvist/ansible-proxmox-apps/commit/97a2433f112cf94af0e5c25832a37cccbfd1d43e))
* **agent:** opencode-local run j-681e3d16ccf420af ([9e486bd](https://github.com/dryvist/ansible-proxmox-apps/commit/9e486bdcdb76c5c0d25072685a5ddb73e2517bd1))
* **agent:** opencode-local run j-a28a9c72d9b8e0aa ([fb2b2a2](https://github.com/dryvist/ansible-proxmox-apps/commit/fb2b2a2620ac4af9984c1ce0d2da51c6801a9719))
* **agent:** opencode-local run j-cb649e3a5d09a244 ([37ff6a6](https://github.com/dryvist/ansible-proxmox-apps/commit/37ff6a65a3c2c9c56333c6d165843f9b5a9160d6))
* **agent:** opencode-local run j-dcafeb02718407f0 ([d2664d1](https://github.com/dryvist/ansible-proxmox-apps/commit/d2664d174e7a4187b2d64229829468d11b17a98f))
* **agent:** zcode run j-2cd02453b848d35c ([990dbfb](https://github.com/dryvist/ansible-proxmox-apps/commit/990dbfbb78f9c4b18b6fe47313df14fc9fdee4bb))
* **agent:** zcode run j-3571419a34e04552 ([ba4a4c4](https://github.com/dryvist/ansible-proxmox-apps/commit/ba4a4c486751bc658007949f2d2c365348b684c8))
* **agent:** zcode run j-634122db7906fdf7 ([da81e83](https://github.com/dryvist/ansible-proxmox-apps/commit/da81e83a5462451ce64bdc25414b7142a6938349))
* **agent:** zcode run j-78ff022e6500a38e ([8cbcadb](https://github.com/dryvist/ansible-proxmox-apps/commit/8cbcadb6e871079741f5a752f531b1231fd0f29a))
* **agent:** zcode run j-94a78340bb65e879 ([8d70406](https://github.com/dryvist/ansible-proxmox-apps/commit/8d70406c4e07fa19372a6439f8cafdff56bd7e66))
* **agent:** zcode run j-97296147d77caaa2 ([0f61191](https://github.com/dryvist/ansible-proxmox-apps/commit/0f61191c3cb23cec4cae519ede9a95b944e593f2))
* **agent:** zcode run j-b1685a216df7db02 ([70fdac7](https://github.com/dryvist/ansible-proxmox-apps/commit/70fdac7572441d4229ee7b3c71b5bbb516ef95b4))
* **agent:** zcode run j-c233c1bec1dbab4b ([1f7f061](https://github.com/dryvist/ansible-proxmox-apps/commit/1f7f0611be5504a0e14a2e3c453479bb60a11754))
* **agent:** zcode run j-c5c9488903a50967 ([04f87d7](https://github.com/dryvist/ansible-proxmox-apps/commit/04f87d747a236c790132a4d3995f232d3c116095))
* **agent:** zcode run j-f8051577f4575bf2 ([e819779](https://github.com/dryvist/ansible-proxmox-apps/commit/e819779657a3261684a8c99fbad2138dfa203b2f))
* **agent:** zcode run j-ff1afbe83433455a ([d51da82](https://github.com/dryvist/ansible-proxmox-apps/commit/d51da827c9bcf56ebff65318957adb457808f962))
* **caches:** add the PyPI, npm and raw download cache roles ([#3397](https://github.com/dryvist/ansible-proxmox-apps/issues/3397)) ([f89cc19](https://github.com/dryvist/ansible-proxmox-apps/commit/f89cc199e760ac72077a4a472c1fda8fb47dba53))
* **ci:** replace the CI Fix caller with a dispatch-only OpenHands caller ([#3764](https://github.com/dryvist/ansible-proxmox-apps/issues/3764)) ([8929598](https://github.com/dryvist/ansible-proxmox-apps/commit/8929598b629e9a72affb6a7bcb22d4c82abf3db0))
* **cribl_stream:** carry the five run tags through metrics, sinks and the AX projection ([#3361](https://github.com/dryvist/ansible-proxmox-apps/issues/3361)) ([7a0ef96](https://github.com/dryvist/ansible-proxmox-apps/commit/7a0ef966d54306aa733af1dc5aef2b10767646ce))
* **cribl_stream:** drop proxy cache spans by prefix and new agent plumbing names ([#3451](https://github.com/dryvist/ansible-proxmox-apps/issues/3451)) ([72ec0b1](https://github.com/dryvist/ansible-proxmox-apps/commit/72ec0b1c7c450a913ba31afe86935865ae7b6860))
* **cribl_stream:** fan out tagged agent telemetry ([#3354](https://github.com/dryvist/ansible-proxmox-apps/issues/3354)) ([da5056f](https://github.com/dryvist/ansible-proxmox-apps/commit/da5056fb123836c969041fbe76097e273aced17f))
* **cribl-stream:** keep declared metadata on local-agent OTLP logs ([#3387](https://github.com/dryvist/ansible-proxmox-apps/issues/3387)) ([2ebb757](https://github.com/dryvist/ansible-proxmox-apps/commit/2ebb75771c966c9954617d103d68e0a47504d20a))
* **cribl:** count Hermes cron runs as VictoriaMetrics metrics ([#3771](https://github.com/dryvist/ansible-proxmox-apps/issues/3771)) ([c93f862](https://github.com/dryvist/ansible-proxmox-apps/commit/c93f862904557b274d74280d887950a41725dfc8))
* **cribl:** derive LLM span metrics from OTLP traces ([#3345](https://github.com/dryvist/ansible-proxmox-apps/issues/3345)) ([8c89cd2](https://github.com/dryvist/ansible-proxmox-apps/commit/8c89cd271417f2f67ba2730374dab29f95f64662))
* **cribl:** forward traces to the OpenTelemetry Collector behind a flag ([#3353](https://github.com/dryvist/ansible-proxmox-apps/issues/3353)) ([dfd20c8](https://github.com/dryvist/ansible-proxmox-apps/commit/dfd20c8fb76a25d8f28f0b9bd1f9e51597c6152f))
* **cribl:** publish Hermes run outcomes as a gauge sample per run ([#3804](https://github.com/dryvist/ansible-proxmox-apps/issues/3804)) ([fbed6f8](https://github.com/dryvist/ansible-proxmox-apps/commit/fbed6f86d71c4489f9d51b14ffd346ad8d915041))
* **cribl:** publish the Hermes cron job profile gauge ([#3783](https://github.com/dryvist/ansible-proxmox-apps/issues/3783)) ([33e91d7](https://github.com/dryvist/ansible-proxmox-apps/commit/33e91d7d02613d605a9bbfcfc1caf6d6702112b2))
* **dashboards:** add the shared ui filter ([#3303](https://github.com/dryvist/ansible-proxmox-apps/issues/3303)) ([09e65f6](https://github.com/dryvist/ansible-proxmox-apps/commit/09e65f668eb0b9367529f82dd23393b20faa4691))
* disable OpenProject converge and skip oci-app containers ([#3201](https://github.com/dryvist/ansible-proxmox-apps/issues/3201)) ([2558165](https://github.com/dryvist/ansible-proxmox-apps/commit/2558165b5304365deeb5eb89625ae4d9bc232424))
* **git-mirror:** refresh the mirrors every five minutes ([#3549](https://github.com/dryvist/ansible-proxmox-apps/issues/3549)) ([4b6e82c](https://github.com/dryvist/ansible-proxmox-apps/commit/4b6e82c25270affe80fdf6c231803abe434f1a58))
* **github_actions_exporter:** export the Actions runner queue ([#3582](https://github.com/dryvist/ansible-proxmox-apps/issues/3582)) ([c8f1d89](https://github.com/dryvist/ansible-proxmox-apps/commit/c8f1d898585624da761a8c4cdc925d8aee1e05e4))
* **github_runner:** allow per-pool limits and add an optional heavy pool ([#3652](https://github.com/dryvist/ansible-proxmox-apps/issues/3652)) ([cd2734a](https://github.com/dryvist/ansible-proxmox-apps/commit/cd2734ab065799e88e17cbfdf1272c6e91c4709b))
* **github_runner:** per-owner registration token paths for review pools ([#3610](https://github.com/dryvist/ansible-proxmox-apps/issues/3610)) ([df0827a](https://github.com/dryvist/ansible-proxmox-apps/commit/df0827aa4731851b9c2db719bb5e39c62a6dec60))
* **github_runner:** read review runner pools from the env document ([#3605](https://github.com/dryvist/ansible-proxmox-apps/issues/3605)) ([f3db1b6](https://github.com/dryvist/ansible-proxmox-apps/commit/f3db1b6bdbc43ce7bb97b0bc5c3083d7502337c3))
* **github-runner:** grow the review pool on the second CI guest ([#3823](https://github.com/dryvist/ansible-proxmox-apps/issues/3823)) ([1644721](https://github.com/dryvist/ansible-proxmox-apps/commit/16447212776cf1cff27138f28f4604071bd514a8))
* **grafana_stack:** add read-only vmauth quota route ([#3564](https://github.com/dryvist/ansible-proxmox-apps/issues/3564)) ([1b4eb7e](https://github.com/dryvist/ansible-proxmox-apps/commit/1b4eb7e91d06c5f9303c800b5fa3364953e35af6))
* **grafana_stack:** deploy the accelerator alert rule from the pinned release ([#3213](https://github.com/dryvist/ansible-proxmox-apps/issues/3213)) ([a603a26](https://github.com/dryvist/ansible-proxmox-apps/commit/a603a2661c25b23ed78c8897690fe40936f6707c))
* **grafana_stack:** deploy the runner guest blocked-process alert from grafana-dashboards v1.45.1 ([#3836](https://github.com/dryvist/ansible-proxmox-apps/issues/3836)) ([f77f04b](https://github.com/dryvist/ansible-proxmox-apps/commit/f77f04b3f8798a8a475995b7fb891c6cb6bd786b))
* **grafana_stack:** deploy the tracker exporter health alert from the pinned release ([#3847](https://github.com/dryvist/ansible-proxmox-apps/issues/3847)) ([746468b](https://github.com/dryvist/ansible-proxmox-apps/commit/746468bfa4948c981a155c54ff7d2c1264dc7131))
* **grafana_stack:** provide the critical Slack env vars ([#3261](https://github.com/dryvist/ansible-proxmox-apps/issues/3261)) ([c7f8ded](https://github.com/dryvist/ansible-proxmox-apps/commit/c7f8ded133ea2972525172f82d3455123c55d053))
* **grafana_stack:** read vmauth tokens from the OpenBao bucket and add a writer route ([#3566](https://github.com/dryvist/ansible-proxmox-apps/issues/3566)) ([d119212](https://github.com/dryvist/ansible-proxmox-apps/commit/d1192127ce7abd2bd8f2c5f356bbfd183889134a))
* **grafana:** add an optional ClickHouse datasource ([#3383](https://github.com/dryvist/ansible-proxmox-apps/issues/3383)) ([c5d708e](https://github.com/dryvist/ansible-proxmox-apps/commit/c5d708eb8431cb90320a9302e21713449aef32b2))
* **grafana:** install panel plugins from the object-storage mirror ([#3356](https://github.com/dryvist/ansible-proxmox-apps/issues/3356)) ([6cd4326](https://github.com/dryvist/ansible-proxmox-apps/commit/6cd4326cf3bd2dff5a4adb32f6337a6852cc4a3d))
* **grafana:** provision the LLM app plugin against the local router ([#3331](https://github.com/dryvist/ansible-proxmox-apps/issues/3331)) ([e1dbf74](https://github.com/dryvist/ansible-proxmox-apps/commit/e1dbf7463d1044559e261da75b0092e409995322))
* **hatchet_docker:** assert the replica floor and derive ingress HA readiness ([#3474](https://github.com/dryvist/ansible-proxmox-apps/issues/3474)) ([234cb88](https://github.com/dryvist/ansible-proxmox-apps/commit/234cb887e8d1628e2721651c5e205b047e30a6d8))
* **hatchet-eval:** send eval LLM requests at low priority ([#3222](https://github.com/dryvist/ansible-proxmox-apps/issues/3222)) ([b0fdaf2](https://github.com/dryvist/ansible-proxmox-apps/commit/b0fdaf28f05e004a8013e08369e58497fd25eb78))
* **hatchet-eval:** tag fill-traffic eval requests for spend-log counting ([#3227](https://github.com/dryvist/ansible-proxmox-apps/issues/3227)) ([376d1fc](https://github.com/dryvist/ansible-proxmox-apps/commit/376d1fc41e79a415d70a83f1114410a9ca9741fb))
* **hatchet:** add a grounded Q&A fill workload with a cron top-up ([#3314](https://github.com/dryvist/ansible-proxmox-apps/issues/3314)) ([58e4886](https://github.com/dryvist/ansible-proxmox-apps/commit/58e4886303cbe24e85d42278d9065f5f4744de3f))
* **hatchet:** add node and promptfoo to the worker image ([#3299](https://github.com/dryvist/ansible-proxmox-apps/issues/3299)) ([c9a2d54](https://github.com/dryvist/ansible-proxmox-apps/commit/c9a2d54ace07107e6d19f04cf43d3312b6750cf9))
* **hatchet:** add release-notes digest task to the gpu-fill worker ([#3324](https://github.com/dryvist/ansible-proxmox-apps/issues/3324)) ([2d6451c](https://github.com/dryvist/ansible-proxmox-apps/commit/2d6451c2f4d399183690db0d4e857130e5aa5c51))
* **hatchet:** add router chat platform kind to the GPU fill worker ([#3309](https://github.com/dryvist/ansible-proxmox-apps/issues/3309)) ([140fa70](https://github.com/dryvist/ansible-proxmox-apps/commit/140fa70331524efc6ab0b0d8a6080516301b355e))
* **hatchet:** enable the GPU fill workload on the local chat routes ([#3315](https://github.com/dryvist/ansible-proxmox-apps/issues/3315)) ([8d29124](https://github.com/dryvist/ansible-proxmox-apps/commit/8d29124ed934c54fa9b29446d91ecb721e3e08dc))
* **hatchet:** schedule a bounded local eval with stored scores ([#3336](https://github.com/dryvist/ansible-proxmox-apps/issues/3336)) ([a281dd8](https://github.com/dryvist/ansible-proxmox-apps/commit/a281dd846d51d1ce17ae40949021c6adcf6fbc90))
* **inventory:** enable the tracker sql_exporter ([#3822](https://github.com/dryvist/ansible-proxmox-apps/issues/3822)) ([1595eea](https://github.com/dryvist/ansible-proxmox-apps/commit/1595eea522f972413b5fc93b4c1598b32e58e36e))
* **leantime:** add native Leantime role ([#3202](https://github.com/dryvist/ansible-proxmox-apps/issues/3202)) ([78534b6](https://github.com/dryvist/ansible-proxmox-apps/commit/78534b66ad162c94bf08a567feecc8b2f7cfa845))
* **nautobot:** enable the read-only MCP token publish in inventory ([#3815](https://github.com/dryvist/ansible-proxmox-apps/issues/3815)) ([eb48260](https://github.com/dryvist/ansible-proxmox-apps/commit/eb48260908759fc500ba7e09df6517396814d9e9))
* **ntfy:** post hermes-all to the status channel ([#3254](https://github.com/dryvist/ansible-proxmox-apps/issues/3254)) ([e45d479](https://github.com/dryvist/ansible-proxmox-apps/commit/e45d47920032fdeef5eafabcfb509b7373807b3e))
* **object_storage:** prefix-scoped lifecycle rules; expire postgres/ noncurrent versions after 1 day ([#3829](https://github.com/dryvist/ansible-proxmox-apps/issues/3829)) ([5373934](https://github.com/dryvist/ansible-proxmox-apps/commit/5373934496affbfb6ac921e0dbd9cf803ac0b827))
* **object_storage:** set the RustFS drive timeout profile ([#3741](https://github.com/dryvist/ansible-proxmox-apps/issues/3741)) ([8b58131](https://github.com/dryvist/ansible-proxmox-apps/commit/8b58131d16b03934084a2aa354c4e6e172b42302))
* **object-storage:** add a private versioned logos bucket ([#3401](https://github.com/dryvist/ansible-proxmox-apps/issues/3401)) ([711ca96](https://github.com/dryvist/ansible-proxmox-apps/commit/711ca9648157b9239a52e793c85fabc7781c7309))
* **openhands:** add an OpenBao Agent unit for the launcher ([#3557](https://github.com/dryvist/ansible-proxmox-apps/issues/3557)) ([3673d3b](https://github.com/dryvist/ansible-proxmox-apps/commit/3673d3b02cbd811ab1461a813ade414f68404373))
* **openhands:** add the role skeleton, inventory group and play ([#3443](https://github.com/dryvist/ansible-proxmox-apps/issues/3443)) ([72790b0](https://github.com/dryvist/ansible-proxmox-apps/commit/72790b0200145ecf63402532368f170feb42f90d))
* **openhands:** enable the service on the openhands host ([5336447](https://github.com/dryvist/ansible-proxmox-apps/commit/5336447344f2c5e189edadd9ecd51ee76d20aba8))
* **openhands:** install Agent Canvas through the package caches ([#3449](https://github.com/dryvist/ansible-proxmox-apps/issues/3449)) ([3d2b743](https://github.com/dryvist/ansible-proxmox-apps/commit/3d2b7434f408ff18eaf576f83ad55e5c01f421b4))
* **openhands:** load the CI-fix event automations through the automation API ([#3708](https://github.com/dryvist/ansible-proxmox-apps/issues/3708)) ([c76595e](https://github.com/dryvist/ansible-proxmox-apps/commit/c76595e5990dae5f51aaa1b0a61e69aa0fe05985))
* **openhands:** pin the automation service to 1.32.1 and the agent server to 1.62.0 ([#3690](https://github.com/dryvist/ansible-proxmox-apps/issues/3690)) ([9063c26](https://github.com/dryvist/ansible-proxmox-apps/commit/9063c261dfd02fa55c7c2b7d35983db11b580032))
* **openhands:** resolve CI-fix agent profiles by name ([#3712](https://github.com/dryvist/ansible-proxmox-apps/issues/3712)) ([7ceb2da](https://github.com/dryvist/ansible-proxmox-apps/commit/7ceb2da5a56dbaa4e9d977f4b0014b1cf6a08ddb))
* **openhands:** run Agent Canvas as one launcher unit ([#3556](https://github.com/dryvist/ansible-proxmox-apps/issues/3556)) ([5a851af](https://github.com/dryvist/ansible-proxmox-apps/commit/5a851af8e3e8289f2a9004592ab743810d5fa3fa))
* **openhands:** turn on the OpenHands service ([#3602](https://github.com/dryvist/ansible-proxmox-apps/issues/3602)) ([5336447](https://github.com/dryvist/ansible-proxmox-apps/commit/5336447344f2c5e189edadd9ecd51ee76d20aba8))
* **playbooks:** add the pull-request reconcile dispatch playbook ([#3641](https://github.com/dryvist/ansible-proxmox-apps/issues/3641)) ([da81e83](https://github.com/dryvist/ansible-proxmox-apps/commit/da81e83a5462451ce64bdc25414b7142a6938349))
* **playbooks:** add the pull-request status post playbook ([#3644](https://github.com/dryvist/ansible-proxmox-apps/issues/3644)) ([692f777](https://github.com/dryvist/ansible-proxmox-apps/commit/692f777267ab669739fb3bec0e98d01ed22f4cef))
* **postgres:** manage max_connections and shared_buffers ([#3739](https://github.com/dryvist/ansible-proxmox-apps/issues/3739)) ([3e992ae](https://github.com/dryvist/ansible-proxmox-apps/commit/3e992ae6f1fd7c8c7dccdc8f571465e21de59946))
* **postgres:** read the pgBackRest bucket name from the credential store ([#3759](https://github.com/dryvist/ansible-proxmox-apps/issues/3759)) ([18b60b3](https://github.com/dryvist/ansible-proxmox-apps/commit/18b60b3625c14a5ad25ee256de31804c0c177ac0))
* **prometheus_stack:** add quota window and reset gauges behind a flag ([#3642](https://github.com/dryvist/ansible-proxmox-apps/issues/3642)) ([990dbfb](https://github.com/dryvist/ansible-proxmox-apps/commit/990dbfbb78f9c4b18b6fe47313df14fc9fdee4bb))
* **prometheus_stack:** add the tracker sql_exporter and read-only Postgres logins ([#3773](https://github.com/dryvist/ansible-proxmox-apps/issues/3773)) ([367d869](https://github.com/dryvist/ansible-proxmox-apps/commit/367d8694b30164cfe989f28d442d830a2cf3cd41))
* **prometheus_stack:** ZCode quota through json_exporter ([#3598](https://github.com/dryvist/ansible-proxmox-apps/issues/3598)) ([bf9d185](https://github.com/dryvist/ansible-proxmox-apps/commit/bf9d185f76165aa8a9b4851787b5e8d4c66c2b45))
* **prometheus:** add an optional direct histogram remote write ([#3348](https://github.com/dryvist/ansible-proxmox-apps/issues/3348)) ([57bbf33](https://github.com/dryvist/ansible-proxmox-apps/commit/57bbf3307d43b9ef18896fc1b51b05397339417f))
* **prometheus:** keep declared serving metrics and the textfile error signal on guest scrapes ([#3635](https://github.com/dryvist/ansible-proxmox-apps/issues/3635)) ([7cc3ba1](https://github.com/dryvist/ansible-proxmox-apps/commit/7cc3ba1ea83a820735dc3460f65761cc1ab0a3f9))
* **prometheus:** keep guest blocked and running process counts ([#3833](https://github.com/dryvist/ansible-proxmox-apps/issues/3833)) ([771aaff](https://github.com/dryvist/ansible-proxmox-apps/commit/771aaff8280656c6c06804f4cf75e8154bd8044f))
* **prometheus:** scrape LLM engines every 5 seconds ([#3344](https://github.com/dryvist/ansible-proxmox-apps/issues/3344)) ([a4ecedc](https://github.com/dryvist/ansible-proxmox-apps/commit/a4ecedca4a602061446e8e3824b81925a4105a1d))
* **prometheus:** scrape media metrics ([#3402](https://github.com/dryvist/ansible-proxmox-apps/issues/3402)) ([05e254c](https://github.com/dryvist/ansible-proxmox-apps/commit/05e254c57d3aa3434f1d644a13223a3d4565f1a6))
* **prometheus:** scrape the 4080 small-model engine ([#3518](https://github.com/dryvist/ansible-proxmox-apps/issues/3518)) ([8b69c4c](https://github.com/dryvist/ansible-proxmox-apps/commit/8b69c4c9ad4fd37998883ef459c1053096ac5183))
* **prometheus:** scrape the per-dataset ZFS exporter on the Proxmox nodes ([#3513](https://github.com/dryvist/ansible-proxmox-apps/issues/3513)) ([9b8118c](https://github.com/dryvist/ansible-proxmox-apps/commit/9b8118c5bea576ac5e604e0183f47b141061e4a8))
* **status_stack:** probe the production Dify and Langflow health endpoints ([#3205](https://github.com/dryvist/ansible-proxmox-apps/issues/3205)) ([0132cd1](https://github.com/dryvist/ansible-proxmox-apps/commit/0132cd138e5122dc8e5bde9463ffeca78b09d513))
* **status-post:** add a spec-driven status post and the shared status-line renderer ([#3808](https://github.com/dryvist/ansible-proxmox-apps/issues/3808)) ([1d540f5](https://github.com/dryvist/ansible-proxmox-apps/commit/1d540f537d71952771bc9751efcb3899f4521329))
* **status-post:** add the GPU utilization post with per-series rows ([#3819](https://github.com/dryvist/ansible-proxmox-apps/issues/3819)) ([072f916](https://github.com/dryvist/ansible-proxmox-apps/commit/072f916e051f91c9183fa4806f50917432747cc8))
* **status-post:** link status lines to their Grafana dashboard ([#3858](https://github.com/dryvist/ansible-proxmox-apps/issues/3858)) ([0b21562](https://github.com/dryvist/ansible-proxmox-apps/commit/0b21562e266ac41d9370aed3b4c5b9f28d4573f3))
* **status-post:** open pull requests are green at 30 ([#3825](https://github.com/dryvist/ansible-proxmox-apps/issues/3825)) ([b6c71bd](https://github.com/dryvist/ansible-proxmox-apps/commit/b6c71bd32ab34def47b54f8ab5e5f3e5be94364c))
* **technitium_dns:** add a forced Log Exporter re-save to reload a stalled export ([#3506](https://github.com/dryvist/ansible-proxmox-apps/issues/3506)) ([82146b1](https://github.com/dryvist/ansible-proxmox-apps/commit/82146b13e0105e8c313e56ec7172ae31d2bed434))
* **technitium_dns:** publish a CNAME for each guest inventory name that differs from its hostname ([#3780](https://github.com/dryvist/ansible-proxmox-apps/issues/3780)) ([df9f98a](https://github.com/dryvist/ansible-proxmox-apps/commit/df9f98a9e1b9ae146b989a0133c3cf9d67ae8f8c))
* **verify-grafana-dashboards:** assert release alert rules are loaded and summarise firing groups ([#3866](https://github.com/dryvist/ansible-proxmox-apps/issues/3866)) ([bf39ed6](https://github.com/dryvist/ansible-proxmox-apps/commit/bf39ed68ed9e301f90b143a9f4b5329f7cb8bf11))
* **vikunja:** add projects read to a token permission set ([#3857](https://github.com/dryvist/ansible-proxmox-apps/issues/3857)) ([b726270](https://github.com/dryvist/ansible-proxmox-apps/commit/b726270a255163419ef49541207463ffe9fd9aba))
* **vikunja:** add selectors for the token loop and the OpenHands trigger ([#3729](https://github.com/dryvist/ansible-proxmox-apps/issues/3729)) ([9d119c9](https://github.com/dryvist/ansible-proxmox-apps/commit/9d119c91d708981b5c8893ff907832ccb8e8ffb5))
* **vikunja:** add the OpenHands trigger project, labels and bot ([#3447](https://github.com/dryvist/ansible-proxmox-apps/issues/3447)) ([f990491](https://github.com/dryvist/ansible-proxmox-apps/commit/f990491b4c1c19fa52d97176b2e52c9ffc59710e))
* **vikunja:** add the task clerk service user ([#3606](https://github.com/dryvist/ansible-proxmox-apps/issues/3606)) ([16a7a66](https://github.com/dryvist/ansible-proxmox-apps/commit/16a7a66e9d36609e475f2b8df6afc52e9da09447))
* **vikunja:** allow webhooks to private addresses ([#3436](https://github.com/dryvist/ansible-proxmox-apps/issues/3436)) ([33fb1c5](https://github.com/dryvist/ansible-proxmox-apps/commit/33fb1c514663b8daea9695424a3fc3ff0bb3a9f6))
* **vikunja:** drop delete actions from the write tier token ([#3762](https://github.com/dryvist/ansible-proxmox-apps/issues/3762)) ([9e23abc](https://github.com/dryvist/ansible-proxmox-apps/commit/9e23abc97b78bcb4e84d2399ff2353d301a3d357))
* **vikunja:** enable Authelia OIDC alongside local login ([#3267](https://github.com/dryvist/ansible-proxmox-apps/issues/3267)) ([e04fdea](https://github.com/dryvist/ansible-proxmox-apps/commit/e04fdea077922b8b47fd264288cdd5ebb2e19808))
* **vikunja:** grant the clerk token projects read ([b726270](https://github.com/dryvist/ansible-proxmox-apps/commit/b726270a255163419ef49541207463ffe9fd9aba))
* **vikunja:** let the clerk add labels, relations and comments ([#3713](https://github.com/dryvist/ansible-proxmox-apps/issues/3713)) ([0a2d496](https://github.com/dryvist/ansible-proxmox-apps/commit/0a2d496167da1fa30d8a91ca41d6fc96bfa23f56))
* **wall:** add optional Grafana kiosk slides to the rotator ([#3346](https://github.com/dryvist/ansible-proxmox-apps/issues/3346)) ([7ece541](https://github.com/dryvist/ansible-proxmox-apps/commit/7ece5419fc7c3fce523355b45aed7b1c51d267f6))
* **wall:** ClickHouse upstream and read-only auth include ([#3216](https://github.com/dryvist/ansible-proxmox-apps/issues/3216)) ([914cbb8](https://github.com/dryvist/ansible-proxmox-apps/commit/914cbb8b9e284c0437711588c4da1bb6a9579e62))
* **wall:** pin MC8 router callers in the wall config ([#3416](https://github.com/dryvist/ansible-proxmox-apps/issues/3416)) ([0c69dfd](https://github.com/dryvist/ansible-proxmox-apps/commit/0c69dfd8dcc5bbd389d0250e4fdc4d2727b95076))
* **wall:** rotate MC7, MC8 and MC9 after LEXICON ([#3374](https://github.com/dryvist/ansible-proxmox-apps/issues/3374)) ([6bc0d55](https://github.com/dryvist/ansible-proxmox-apps/commit/6bc0d55f62fb9ded4ee8088e6643467853b76803))
* **wall:** serve the LEXICON word-cloud feed from ClickHouse ([#3214](https://github.com/dryvist/ansible-proxmox-apps/issues/3214)) ([deb8772](https://github.com/dryvist/ansible-proxmox-apps/commit/deb87725f05417806853ad1e1e6d5eee1c6afa41))
* **youtrack:** reconcile Hub OAuth module and identity links ([#3288](https://github.com/dryvist/ansible-proxmox-apps/issues/3288)) ([8e596d3](https://github.com/dryvist/ansible-proxmox-apps/commit/8e596d356d9d4ee35b7cfc7c541a5305cafa9481))
* **zammad:** gate the app-agent token publish separately and enable it ([bc2a96d](https://github.com/dryvist/ansible-proxmox-apps/commit/bc2a96d0cdbed8aa61aed00519f302531971e163))
* **zammad:** seed the webhooks and triggers through the bootstrap ([#3687](https://github.com/dryvist/ansible-proxmox-apps/issues/3687)) ([e819779](https://github.com/dryvist/ansible-proxmox-apps/commit/e819779657a3261684a8c99fbad2138dfa203b2f))
* **zammad:** start the zammad-triage agent on high-priority tickets ([#3551](https://github.com/dryvist/ansible-proxmox-apps/issues/3551)) ([4c7e71c](https://github.com/dryvist/ansible-proxmox-apps/commit/4c7e71c765d20db5395ac9ce3e0071b398d5b0d6))


### Bug Fixes

* **agent_sandbox:** keep job credentials valid for the whole job runtime ([#3488](https://github.com/dryvist/ansible-proxmox-apps/issues/3488)) ([d232c24](https://github.com/dryvist/ansible-proxmox-apps/commit/d232c243d9a93c4af5713b0442f258bb9f02c2f6))
* **agent_sandbox:** let dispatcher jobs publish on the sandbox host ([#3530](https://github.com/dryvist/ansible-proxmox-apps/issues/3530)) ([27d7142](https://github.com/dryvist/ansible-proxmox-apps/commit/27d71427bd4c62d3a3f95f9b589114d2d5a24d7e))
* **agent_sandbox:** load the deny list from role vars ([#3266](https://github.com/dryvist/ansible-proxmox-apps/issues/3266)) ([a313375](https://github.com/dryvist/ansible-proxmox-apps/commit/a3133753c212bde08477e57fcc93df41d595b440))
* **agent_sandbox:** pin the CI resolver checksum for the current source commit ([#3660](https://github.com/dryvist/ansible-proxmox-apps/issues/3660)) ([01922ea](https://github.com/dryvist/ansible-proxmox-apps/commit/01922eaa2168d34c566692c99635e9d5b0beaa45))
* **agent_sandbox:** pull compose images in a bounded task before compose up ([#3532](https://github.com/dryvist/ansible-proxmox-apps/issues/3532)) ([37ff6a6](https://github.com/dryvist/ansible-proxmox-apps/commit/37ff6a65a3c2c9c56333c6d165843f9b5a9160d6))
* **agent_sandbox:** read the CI resolver workbook repository from the environment ([#3673](https://github.com/dryvist/ansible-proxmox-apps/issues/3673)) ([171534c](https://github.com/dryvist/ansible-proxmox-apps/commit/171534c8bc03d3676c4d27726cab8e86ee264c80))
* **agent_sandbox:** read the repository list variable from the environment ([#3675](https://github.com/dryvist/ansible-proxmox-apps/issues/3675)) ([ba4a4c4](https://github.com/dryvist/ansible-proxmox-apps/commit/ba4a4c486751bc658007949f2d2c365348b684c8))
* **agent_sandbox:** read the web image repository from the environment ([#3638](https://github.com/dryvist/ansible-proxmox-apps/issues/3638)) ([04f87d7](https://github.com/dryvist/ansible-proxmox-apps/commit/04f87d747a236c790132a4d3995f232d3c116095))
* **agent_sandbox:** skip the result bundle when the job branch has no new commits ([#3609](https://github.com/dryvist/ansible-proxmox-apps/issues/3609)) ([aef8a16](https://github.com/dryvist/ansible-proxmox-apps/commit/aef8a1627c53662a12568b22d1f5f9e7b80604fe))
* **apt_recovery:** repair broken dependencies with apt state fixed ([#3579](https://github.com/dryvist/ansible-proxmox-apps/issues/3579)) ([85b0d45](https://github.com/dryvist/ansible-proxmox-apps/commit/85b0d451ba9e1772047c3a1483f298efc3f099bd))
* **apt_recovery:** run package-free fix-broken repair ([#3580](https://github.com/dryvist/ansible-proxmox-apps/issues/3580)) ([182eb66](https://github.com/dryvist/ansible-proxmox-apps/commit/182eb662be6e5c7495d53904550570cbcb325d27))
* **ci:** disable contract checkout credential persistence ([ef12844](https://github.com/dryvist/ansible-proxmox-apps/commit/ef1284483b76e3db6db801ae26fbeb61d005f631))
* **ci:** stop persisting checkout credentials in contract workflows ([#3379](https://github.com/dryvist/ansible-proxmox-apps/issues/3379)) ([ef12844](https://github.com/dryvist/ansible-proxmox-apps/commit/ef1284483b76e3db6db801ae26fbeb61d005f631))
* **cribl_stream:** accept agent accelerator in AX projection ([dce6cbe](https://github.com/dryvist/ansible-proxmox-apps/commit/dce6cbed90a0172ec1b0a0720ba4906c68c07841))
* **cribl_stream:** accept the agent accelerator value in the AX projection ([#3364](https://github.com/dryvist/ansible-proxmox-apps/issues/3364)) ([dce6cbe](https://github.com/dryvist/ansible-proxmox-apps/commit/dce6cbed90a0172ec1b0a0720ba4906c68c07841))
* **cribl_stream:** apply the plumbing span drop list to the Splunk trace leg ([#3403](https://github.com/dryvist/ansible-proxmox-apps/issues/3403)) ([065bfd8](https://github.com/dryvist/ansible-proxmox-apps/commit/065bfd8d527b56b38d2450312d476b0ea8ed8890))
* **cribl_stream:** drop non-llm indexes on the llm HEC output ([#3316](https://github.com/dryvist/ansible-proxmox-apps/issues/3316)) ([7bfaf4b](https://github.com/dryvist/ansible-proxmox-apps/commit/7bfaf4b5c2169b0b51c209d35f74974f97489a3f))
* **cribl_stream:** drop router health-check spans before Phoenix ([#3414](https://github.com/dryvist/ansible-proxmox-apps/issues/3414)) ([d256ca5](https://github.com/dryvist/ansible-proxmox-apps/commit/d256ca5d431437baaec4ab502a67f5c3e9b36a35))
* **cribl_stream:** keep span metric labels and count agent runs ([#3422](https://github.com/dryvist/ansible-proxmox-apps/issues/3422)) ([17c7621](https://github.com/dryvist/ansible-proxmox-apps/commit/17c7621bbee50768d5d4d92ebc40721537092486))
* **cribl_stream:** load run dimensions in bulk render fixture ([a34f025](https://github.com/dryvist/ansible-proxmox-apps/commit/a34f025a9a04e58af3002952a3209ca85ffd809e))
* **cribl_stream:** load run-tag defaults in the pipeline render test ([#3363](https://github.com/dryvist/ansible-proxmox-apps/issues/3363)) ([a34f025](https://github.com/dryvist/ansible-proxmox-apps/commit/a34f025a9a04e58af3002952a3209ca85ffd809e))
* **cribl_stream:** make the Arize AX sink optional ([#3393](https://github.com/dryvist/ansible-proxmox-apps/issues/3393)) ([adefc1e](https://github.com/dryvist/ansible-proxmox-apps/commit/adefc1e305d8cb59bb7748ab3cc355318704060a))
* **cribl_stream:** map router trace names and caller tags for Langfuse ([#3337](https://github.com/dryvist/ansible-proxmox-apps/issues/3337)) ([a530c89](https://github.com/dryvist/ansible-proxmox-apps/commit/a530c89c37f18de527703fa095f5d0e8239949fd))
* **cribl_stream:** match OTEL drop prefixes without an arrow function ([#3818](https://github.com/dryvist/ansible-proxmox-apps/issues/3818)) ([6e783ff](https://github.com/dryvist/ansible-proxmox-apps/commit/6e783ffa0bc3297a3555a665008634282f3c6fac))
* **cribl_stream:** render the llm index guard without the post-processing pipeline var ([#3317](https://github.com/dryvist/ansible-proxmox-apps/issues/3317)) ([b33d3a1](https://github.com/dryvist/ansible-proxmox-apps/commit/b33d3a1891cb814fdd0e4b93549d6c580ffa5fd6))
* **cribl_stream:** send only mlx:metrics events through the MLX pack to the LLM HEC output ([#3206](https://github.com/dryvist/ansible-proxmox-apps/issues/3206)) ([61e3333](https://github.com/dryvist/ansible-proxmox-apps/commit/61e33338e7dda2f85f9870ffd576e6124878eb7a))
* **cribl:** make Suppress key expressions JavaScript template literals ([#3799](https://github.com/dryvist/ansible-proxmox-apps/issues/3799)) ([c10567d](https://github.com/dryvist/ansible-proxmox-apps/commit/c10567d58ddb979b0d0e679e57ebc0638ff45629))
* **cribl:** publish the Hermes cron run counter ([#3785](https://github.com/dryvist/ansible-proxmox-apps/issues/3785)) ([5f867dd](https://github.com/dryvist/ansible-proxmox-apps/commit/5f867dd61e37be3219792e75be32c787503cbeae))
* **cribl:** replace nullish operators in OTEL pipeline expressions ([#3803](https://github.com/dryvist/ansible-proxmox-apps/issues/3803)) ([9a082b2](https://github.com/dryvist/ansible-proxmox-apps/commit/9a082b2a0830248ece9b06f9a684ab2f8f4b1bcf))
* **cribl:** route Prometheus samples through indexed pipeline ([#3199](https://github.com/dryvist/ansible-proxmox-apps/issues/3199)) ([c9ac169](https://github.com/dryvist/ansible-proxmox-apps/commit/c9ac1695a99ad9e975e3f88b712d11375c894f83))
* **cribl:** use the publish_metrics fields schema in metric pipelines ([#3795](https://github.com/dryvist/ansible-proxmox-apps/issues/3795)) ([9619132](https://github.com/dryvist/ansible-proxmox-apps/commit/9619132e8daa2497a69e4ed58a6da0e2623e0aa0))
* **deps:** bump ansible-secrets-management v0.60.2 -&gt; v0.60.3 ([#3197](https://github.com/dryvist/ansible-proxmox-apps/issues/3197)) ([fe41f3a](https://github.com/dryvist/ansible-proxmox-apps/commit/fe41f3a5d9670149c4e9d82db84a7d4a63d9deab))
* **deps:** bump Gatus to v5.38.0 ([#3188](https://github.com/dryvist/ansible-proxmox-apps/issues/3188)) ([6530754](https://github.com/dryvist/ansible-proxmox-apps/commit/65307543ce557d7f3949d5ec0c60fa4bfc1d2621))
* **deps:** bump nix-agent-sandbox v1.10.6 -&gt; v1.11.1 ([#3191](https://github.com/dryvist/ansible-proxmox-apps/issues/3191)) ([0be6947](https://github.com/dryvist/ansible-proxmox-apps/commit/0be6947b76c203bd4018be3c7941c0971558188d))
* **deps:** bump nix-agent-sandbox v1.11.1 -&gt; v1.11.3 ([#3198](https://github.com/dryvist/ansible-proxmox-apps/issues/3198)) ([678313d](https://github.com/dryvist/ansible-proxmox-apps/commit/678313dfba7ba6590ea13e3e15110a8f3c012cfe))
* **deps:** bump RustFS to 1.0.4 ([#3180](https://github.com/dryvist/ansible-proxmox-apps/issues/3180)) ([d85bb33](https://github.com/dryvist/ansible-proxmox-apps/commit/d85bb338c5f254b29e0b1c8fdd94db8965a1e759))
* **deps:** pin ansible-secrets-management to v0.82.1 ([#3438](https://github.com/dryvist/ansible-proxmox-apps/issues/3438)) ([f1ddf00](https://github.com/dryvist/ansible-proxmox-apps/commit/f1ddf009955f302e1374c3898cf9c7aafc1a923d))
* **deps:** pin ansible-secrets-management to v0.97.0 ([#3577](https://github.com/dryvist/ansible-proxmox-apps/issues/3577)) ([8b1673b](https://github.com/dryvist/ansible-proxmox-apps/commit/8b1673b466b460641e879613cc5668896f414e0a))
* **deps:** pin ansible-secrets-management v0.113.0 ([#3679](https://github.com/dryvist/ansible-proxmox-apps/issues/3679)) ([da9e459](https://github.com/dryvist/ansible-proxmox-apps/commit/da9e459d639b5270eeb38452a9a9df801d98f360))
* **deps:** pin dryvist.secrets_management to v0.60.2 ([#3193](https://github.com/dryvist/ansible-proxmox-apps/issues/3193)) ([664ef7a](https://github.com/dryvist/ansible-proxmox-apps/commit/664ef7a2aad1c13260c283d03a8dda02656953fc))
* **deps:** resolve homelab-contracts from jpe-ansible ([#3664](https://github.com/dryvist/ansible-proxmox-apps/issues/3664)) ([02da2bd](https://github.com/dryvist/ansible-proxmox-apps/commit/02da2bd8e0fd025eb2fb53ab100a54c846cc32f0))
* **deps:** update grafana-dashboards to v1.12.0 ([#3194](https://github.com/dryvist/ansible-proxmox-apps/issues/3194)) ([65e882f](https://github.com/dryvist/ansible-proxmox-apps/commit/65e882f3eb9c699648218efb1345eab426853a50))
* **deps:** update prometheus-homelab-rules digest to 5dea2df ([#3715](https://github.com/dryvist/ansible-proxmox-apps/issues/3715)) ([dc978c0](https://github.com/dryvist/ansible-proxmox-apps/commit/dc978c019fe82764b7f02a5bec3f51c7330f6fc6))
* **deps:** update the nix-agent-sandbox agent image to v1.15.0 ([#3519](https://github.com/dryvist/ansible-proxmox-apps/issues/3519)) ([2654800](https://github.com/dryvist/ansible-proxmox-apps/commit/26548009a4d617bbe218d46685c7153fc6abc5ab))
* **devpi_server:** install python3-packaging for the pip task ([#3697](https://github.com/dryvist/ansible-proxmox-apps/issues/3697)) ([6a4436f](https://github.com/dryvist/ansible-proxmox-apps/commit/6a4436ffdde38def2f35aac33a4d6ef8c85ae64d))
* **devpi_server:** install sudo for the service-user init step ([#3701](https://github.com/dryvist/ansible-proxmox-apps/issues/3701)) ([ba75e1d](https://github.com/dryvist/ansible-proxmox-apps/commit/ba75e1d4608dfef31f16faef4d4d62615310bdce))
* **docker_engine:** render the Docker apt repository line on one line ([#3196](https://github.com/dryvist/ansible-proxmox-apps/issues/3196)) ([270ba66](https://github.com/dryvist/ansible-proxmox-apps/commit/270ba663db1b89e6d3a9d0f7c01b0a908a8fb265))
* **e2e:** count Splunk query errors in the sentinel wait ([180978f](https://github.com/dryvist/ansible-proxmox-apps/commit/180978f077e571b22d25bd45ca85ee701e655db8))
* **gatus:** check the Dify health endpoint ([#3646](https://github.com/dryvist/ansible-proxmox-apps/issues/3646)) ([1f7f061](https://github.com/dryvist/ansible-proxmox-apps/commit/1f7f0611be5504a0e14a2e3c453479bb60a11754))
* **github_actions_exporter:** runner-group org source, verify play become, skip message ([#3591](https://github.com/dryvist/ansible-proxmox-apps/issues/3591)) ([bfc1ba6](https://github.com/dryvist/ansible-proxmox-apps/commit/bfc1ba675c5502e1c2d00281dcdf5512082fd0e3))
* **github_runner:** gather the capacity facts the pool gate reads ([#3671](https://github.com/dryvist/ansible-proxmox-apps/issues/3671)) ([27dc13c](https://github.com/dryvist/ansible-proxmox-apps/commit/27dc13c1a09c66b81b90bac0aa27c5f7683a0767))
* **github_runner:** initialise the capacity demand list ([#3656](https://github.com/dryvist/ansible-proxmox-apps/issues/3656)) ([d6c53df](https://github.com/dryvist/ansible-proxmox-apps/commit/d6c53df4e4d067ab18b68e65a65f3aaca84c9e28))
* **github_runner:** judge only installed runner units in check mode ([#3838](https://github.com/dryvist/ansible-proxmox-apps/issues/3838)) ([77f05a0](https://github.com/dryvist/ansible-proxmox-apps/commit/77f05a09c4e2607f64691afdb7ad5a051d01af46))
* **github_runner:** let the capacity check pass on a host with no pools ([d6c53df](https://github.com/dryvist/ansible-proxmox-apps/commit/d6c53df4e4d067ab18b68e65a65f3aaca84c9e28))
* **github_runner:** size docker-host pools to fit the pool-limit gate ([#3837](https://github.com/dryvist/ansible-proxmox-apps/issues/3837)) ([457be93](https://github.com/dryvist/ansible-proxmox-apps/commit/457be93eb33147af79dda887f1211c5a0774b6e7))
* **github-runner:** age-clean the _diag slot directories ([#3292](https://github.com/dryvist/ansible-proxmox-apps/issues/3292)) ([3d024c9](https://github.com/dryvist/ansible-proxmox-apps/commit/3d024c9f4fc329af7d6cd90c0a8df7164d55c6fe))
* **github-runner:** fit the second CI guest pools inside the capacity gate ([#3835](https://github.com/dryvist/ansible-proxmox-apps/issues/3835)) ([349a0de](https://github.com/dryvist/ansible-proxmox-apps/commit/349a0de07f99889630458e3b3d84791d692f3f79))
* **github-runner:** fit the second CI guest's pools inside the capacity gate ([349a0de](https://github.com/dryvist/ansible-proxmox-apps/commit/349a0de07f99889630458e3b3d84791d692f3f79))
* **grafana_stack:** converge the stack and its provisioning as separate tagged parts ([#3192](https://github.com/dryvist/ansible-proxmox-apps/issues/3192)) ([9d5ba61](https://github.com/dryvist/ansible-proxmox-apps/commit/9d5ba61d47355aa203f6c0a95fd79e8bf4ffea4f))
* **grafana_stack:** deploy the critical Slack contact point ([#3435](https://github.com/dryvist/ansible-proxmox-apps/issues/3435)) ([cb0a7e3](https://github.com/dryvist/ansible-proxmox-apps/commit/cb0a7e3aa92afb04bfba47aa36e65f6c33b80600))
* **grafana_stack:** deploy the critical Slack contact point with the accelerator rule ([cb0a7e3](https://github.com/dryvist/ansible-proxmox-apps/commit/cb0a7e3aa92afb04bfba47aa36e65f6c33b80600))
* **grafana_stack:** pin grafana-dashboards v1.47.1 ([#3854](https://github.com/dryvist/ansible-proxmox-apps/issues/3854)) ([d7144f7](https://github.com/dryvist/ansible-proxmox-apps/commit/d7144f77a23c32a858e029cae1b594bd50b0d9ab))
* **grafana_stack:** repeat critical alert notifications every 24h ([#3674](https://github.com/dryvist/ansible-proxmox-apps/issues/3674)) ([4d96150](https://github.com/dryvist/ansible-proxmox-apps/commit/4d9615047e5a094d4cd90fa48130380598a9b2b8))
* **grafana_stack:** repeat non-critical alerts every 24h ([#3255](https://github.com/dryvist/ansible-proxmox-apps/issues/3255)) ([fb3f492](https://github.com/dryvist/ansible-proxmox-apps/commit/fb3f492745997be8dd9acdab4819891e4699c764))
* **grafana_stack:** write provisioning files before the stack restart and health check ([#3472](https://github.com/dryvist/ansible-proxmox-apps/issues/3472)) ([ae72fe6](https://github.com/dryvist/ansible-proxmox-apps/commit/ae72fe6fb0dedda8ad1ba4c1d85e6323123f28a3))
* **grafana:** group alert notifications by alert name at the root ([#3287](https://github.com/dryvist/ansible-proxmox-apps/issues/3287)) ([dfbd30e](https://github.com/dryvist/ansible-proxmox-apps/commit/dfbd30e090f763bea77e5e39c99bb70267e4322f))
* **hatchet_docker:** run the worker-token read in check mode ([#3258](https://github.com/dryvist/ansible-proxmox-apps/issues/3258)) ([3256fe3](https://github.com/dryvist/ansible-proxmox-apps/commit/3256fe35989d35fe7c419659e3b6157355bf3f0f))
* **hatchet:** disable the GPU fill workload on docker_ai ([#3320](https://github.com/dryvist/ansible-proxmox-apps/issues/3320)) ([6a11673](https://github.com/dryvist/ansible-proxmox-apps/commit/6a116736c936669afc073d8b812abb35ef13dbc1))
* **homepage:** retire the source-build unit before compose deploys ([#3293](https://github.com/dryvist/ansible-proxmox-apps/issues/3293)) ([1f84363](https://github.com/dryvist/ansible-proxmox-apps/commit/1f843638978588a94e19654c486410b7027931d0))
* **inventory:** add host variables with a pinned host key ([#3555](https://github.com/dryvist/ansible-proxmox-apps/issues/3555)) ([00961a6](https://github.com/dryvist/ansible-proxmox-apps/commit/00961a61861f2f089d1fde3a569f749e3d27ab95))
* **inventory:** keep the classify guest out of the GPU engine scrape ([#3790](https://github.com/dryvist/ansible-proxmox-apps/issues/3790)) ([9552f49](https://github.com/dryvist/ansible-proxmox-apps/commit/9552f49861805acc446d5b7d88da073033c4a2e1))
* **inventory:** use the keystone webhook key for platform alerts ([#3600](https://github.com/dryvist/ansible-proxmox-apps/issues/3600)) ([fa125b9](https://github.com/dryvist/ansible-proxmox-apps/commit/fa125b95607c8928a74fe7610e87822a7ff5125e))
* **leantime:** make storage/framework writable by the PHP-FPM user ([#3247](https://github.com/dryvist/ansible-proxmox-apps/issues/3247)) ([b9f538d](https://github.com/dryvist/ansible-proxmox-apps/commit/b9f538d9e13dc08677f1235853f8786d4e75a70e))
* **leantime:** make storage/framework writable by the PHP-FPM user ([#3248](https://github.com/dryvist/ansible-proxmox-apps/issues/3248)) ([70fdac7](https://github.com/dryvist/ansible-proxmox-apps/commit/70fdac7572441d4229ee7b3c71b5bbb516ef95b4))
* **media:** keep the media child log when its run times out ([#3412](https://github.com/dryvist/ansible-proxmox-apps/issues/3412)) ([a259141](https://github.com/dryvist/ansible-proxmox-apps/commit/a259141e7be0438e5951eec1388cbc6677ccc383))
* **media:** refuse to converge a stale media-stack checkout ([#3455](https://github.com/dryvist/ansible-proxmox-apps/issues/3455)) ([f265d07](https://github.com/dryvist/ansible-proxmox-apps/commit/f265d07a9f7177f3d08940bc87786c39ee1c8141))
* mint the status post read token with pull request read ([#3688](https://github.com/dryvist/ansible-proxmox-apps/issues/3688)) ([0569cf8](https://github.com/dryvist/ansible-proxmox-apps/commit/0569cf8e2fd489063bb962210375001cb672679a))
* **molecule:** sign postgres_patroni test certificates one node at a time ([#3782](https://github.com/dryvist/ansible-proxmox-apps/issues/3782)) ([aae6478](https://github.com/dryvist/ansible-proxmox-apps/commit/aae6478c02d7cc92d6426ccd623ab4b44e8e0808))
* **monitor-targets:** skip guests published as stopped ([#3265](https://github.com/dryvist/ansible-proxmox-apps/issues/3265)) ([2c13208](https://github.com/dryvist/ansible-proxmox-apps/commit/2c13208a1e6ff99b8287473c77f01d11d9e471e0))
* **nautobot:** let the MCP token publish run in check mode ([#3824](https://github.com/dryvist/ansible-proxmox-apps/issues/3824)) ([8c7aef6](https://github.com/dryvist/ansible-proxmox-apps/commit/8c7aef6dcf289b0efe0903caf93bc4077c170279))
* **nautobot:** load the nautobot role defaults in the service-token playbook ([#3563](https://github.com/dryvist/ansible-proxmox-apps/issues/3563)) ([eaab3fc](https://github.com/dryvist/ansible-proxmox-apps/commit/eaab3fc9afa44020f8a8eefa65cd2f9bc078b9bd))
* **ntfy_docker:** drop the hermes-all topic and name the ext-notify webhook leaf ([#3685](https://github.com/dryvist/ansible-proxmox-apps/issues/3685)) ([49f8659](https://github.com/dryvist/ansible-proxmox-apps/commit/49f86591606bfd830133600c55cfb08cc8e4b162))
* **ntfy_docker:** reopen a recent closed ticket with state open ([#3467](https://github.com/dryvist/ansible-proxmox-apps/issues/3467)) ([92fa620](https://github.com/dryvist/ansible-proxmox-apps/commit/92fa62084651fef8384cabdbf9612de611878d71))
* **ntfy:** keep router-budget on the all-alerts Slack channel ([#3275](https://github.com/dryvist/ansible-proxmox-apps/issues/3275)) ([9d59f0d](https://github.com/dryvist/ansible-proxmox-apps/commit/9d59f0dfcb85f701377bc5d92fd18f16d9584543))
* **ntfy:** post report and noise topics only to their own channels ([#3249](https://github.com/dryvist/ansible-proxmox-apps/issues/3249)) ([6fad82a](https://github.com/dryvist/ansible-proxmox-apps/commit/6fad82a7105fbb0b046ebe5d2c8d0d9183685a08))
* **ntfy:** remove the hermes-alerts topic ([#3574](https://github.com/dryvist/ansible-proxmox-apps/issues/3574)) ([0de8a3b](https://github.com/dryvist/ansible-proxmox-apps/commit/0de8a3b893b7e8059393c36f4526759a1358e0b1))
* **object_storage:** restart RustFS when its binary changes ([#3189](https://github.com/dryvist/ansible-proxmox-apps/issues/3189)) ([9388931](https://github.com/dryvist/ansible-proxmox-apps/commit/9388931e5441ee0c31e3e1993d7684e4ff82cb10))
* **openbao:** fetch the grafana-alerts domain only when grafana_group is in the run ([#3281](https://github.com/dryvist/ansible-proxmox-apps/issues/3281)) ([b9379f8](https://github.com/dryvist/ansible-proxmox-apps/commit/b9379f81f387fa3a9eae4ac6cf66fe5ce04debc1))
* **openhands:** skip the Node.js runtime when check mode only previews its directory ([#3603](https://github.com/dryvist/ansible-proxmox-apps/issues/3603)) ([634cacf](https://github.com/dryvist/ansible-proxmox-apps/commit/634cacf3caca07274e195e0e04519f579d9a756e))
* **postgres:** accept a complete pgBackRest credential record ([#3786](https://github.com/dryvist/ansible-proxmox-apps/issues/3786)) ([c67c974](https://github.com/dryvist/ansible-proxmox-apps/commit/c67c97483a1f38ff34982a1fa36726a03c2f6c55))
* **postgres:** fail the converge when the pgBackRest credential is unreadable ([#3766](https://github.com/dryvist/ansible-proxmox-apps/issues/3766)) ([dad5ad9](https://github.com/dryvist/ansible-proxmox-apps/commit/dad5ad934e2bce7262e72691beef155b388cf298))
* **postgres:** retry the PGDG key fetch ([#3398](https://github.com/dryvist/ansible-proxmox-apps/issues/3398)) ([1a4a6c7](https://github.com/dryvist/ansible-proxmox-apps/commit/1a4a6c7ae77b772ccf82eec8c4de4c6ca33b990a))
* **postgres:** start the initial full pgBackRest backup detached under its systemd unit ([#3807](https://github.com/dryvist/ansible-proxmox-apps/issues/3807)) ([55dbc44](https://github.com/dryvist/ansible-proxmox-apps/commit/55dbc44ab9c3256393e1b8b88ef37bccd0581694))
* **pr-status-post:** name each accelerator lane and print whole percents ([#3704](https://github.com/dryvist/ansible-proxmox-apps/issues/3704)) ([9f80512](https://github.com/dryvist/ansible-proxmox-apps/commit/9f805123ec14f9874bc227e97b1fb0094b9d452b))
* **pre-commit:** wait for the ansible-lint lock without busy-polling ([#3264](https://github.com/dryvist/ansible-proxmox-apps/issues/3264)) ([a4b1725](https://github.com/dryvist/ansible-proxmox-apps/commit/a4b17255d37255c0136a574ae3f39933acc4e80e))
* **prometheus-stack:** render blackbox job targets as lists ([#3307](https://github.com/dryvist/ansible-proxmox-apps/issues/3307)) ([075becc](https://github.com/dryvist/ansible-proxmox-apps/commit/075becc393ca582c6ba90db7bedc1d133d6bdb47))
* **prometheus:** label accelerator scrapes by inventory ownership ([#3338](https://github.com/dryvist/ansible-proxmox-apps/issues/3338)) ([73f7ea8](https://github.com/dryvist/ansible-proxmox-apps/commit/73f7ea86b5c9cefc092dd35a44108e867ff25d76))
* **prometheus:** name the model on the GPU engine scrape ([#3406](https://github.com/dryvist/ansible-proxmox-apps/issues/3406)) ([c5ec3f1](https://github.com/dryvist/ansible-proxmox-apps/commit/c5ec3f145208513d347aa2782652d0396b5905af))
* **prometheus:** set 30s scrape timeout on node_exporter jobs ([#3294](https://github.com/dryvist/ansible-proxmox-apps/issues/3294)) ([747da7c](https://github.com/dryvist/ansible-proxmox-apps/commit/747da7c9c1a4c1557f0a48a88f76bdc18f883377))
* **raw_cache:** name the syslog tags with underscores ([#3619](https://github.com/dryvist/ansible-proxmox-apps/issues/3619)) ([ada534b](https://github.com/dryvist/ansible-proxmox-apps/commit/ada534bd32318eb279eb327b6bc2bb5b1e0d457c))
* **raw_cache:** own the cache directory as the nginx worker user ([#3622](https://github.com/dryvist/ansible-proxmox-apps/issues/3622)) ([ce75391](https://github.com/dryvist/ansible-proxmox-apps/commit/ce753918d36508c967f5d5543e2cbe50b7dacbbf))
* **raw_cache:** run the nginx key inspection in check mode ([#3620](https://github.com/dryvist/ansible-proxmox-apps/issues/3620)) ([ebf2dcb](https://github.com/dryvist/ansible-proxmox-apps/commit/ebf2dcb6b3152fd5b4158663b5eacae6231b0380))
* **raw_cache:** set the upstream certificate verify depth ([#3626](https://github.com/dryvist/ansible-proxmox-apps/issues/3626)) ([7bf6058](https://github.com/dryvist/ansible-proxmox-apps/commit/7bf605891da6398397459a9eabbf4229c27ff020))
* **raw_cache:** size the proxy buffers for release redirects ([#3621](https://github.com/dryvist/ansible-proxmox-apps/issues/3621)) ([51cd606](https://github.com/dryvist/ansible-proxmox-apps/commit/51cd606d7ac242ae996cc13d0aa7586cd74fa5ae))
* **raw_cache:** take the listen port from the published constants ([#3618](https://github.com/dryvist/ansible-proxmox-apps/issues/3618)) ([4b58cf6](https://github.com/dryvist/ansible-proxmox-apps/commit/4b58cf6f7e205def72cf1b3001dadf4632994fe0))
* **raw_cache:** use valid syslog tags in the nginx config ([ada534b](https://github.com/dryvist/ansible-proxmox-apps/commit/ada534bd32318eb279eb327b6bc2bb5b1e0d457c))
* **renovate:** take first-party releases as soon as they exist ([#3421](https://github.com/dryvist/ansible-proxmox-apps/issues/3421)) ([e66a621](https://github.com/dryvist/ansible-proxmox-apps/commit/e66a621284f744eb50f1e9a0604ffa489679763a))
* reword a changelog entry that names a guarded domain ([#3203](https://github.com/dryvist/ansible-proxmox-apps/issues/3203)) ([6cec0a6](https://github.com/dryvist/ansible-proxmox-apps/commit/6cec0a662df30dfc4e4c4c3d0297c6d95f47f432))
* **roles:** give release downloads a 60 s timeout ([#3502](https://github.com/dryvist/ansible-proxmox-apps/issues/3502)) ([4e37f30](https://github.com/dryvist/ansible-proxmox-apps/commit/4e37f3053061c61baa85b2ab2193471c092d8630))
* **scripts:** set the macOS fork-safety variable for Ansible runs ([#3562](https://github.com/dryvist/ansible-proxmox-apps/issues/3562)) ([ae04564](https://github.com/dryvist/ansible-proxmox-apps/commit/ae045648244d585ed4dcb3e1661728e3fdf3ba52))
* **service_deadman:** auto-create off-site healthchecks checks on first ping ([cd1416a](https://github.com/dryvist/ansible-proxmox-apps/commit/cd1416a899cb643cf871f9baca05b69c3537fb9f))
* **service_deadman:** create the off-site check on its first ping ([#3800](https://github.com/dryvist/ansible-proxmox-apps/issues/3800)) ([cd1416a](https://github.com/dryvist/ansible-proxmox-apps/commit/cd1416a899cb643cf871f9baca05b69c3537fb9f))
* **site:** keep the *_SECRET_ID_CIDR, *_CIDR and *_CIDRS keys in the platform env filter ([#3571](https://github.com/dryvist/ansible-proxmox-apps/issues/3571)) ([5f9d917](https://github.com/dryvist/ansible-proxmox-apps/commit/5f9d9175ed02a22182d4e9a9b214ff422732ce0d))
* **site:** keep the PR reconcile inputs from the env document ([#3793](https://github.com/dryvist/ansible-proxmox-apps/issues/3793)) ([482950a](https://github.com/dryvist/ansible-proxmox-apps/commit/482950ad3e00e2198a51b5d0d471f113a7e97393))
* **slack:** move Slack secrets under secrets-external/slack ([#3466](https://github.com/dryvist/ansible-proxmox-apps/issues/3466)) ([804325a](https://github.com/dryvist/ansible-proxmox-apps/commit/804325a71e06c12f61d506cb609fed3b1eaf603e))
* **status_stack:** give autokuma its own tag and tag status tasks by component ([#3190](https://github.com/dryvist/ansible-proxmox-apps/issues/3190)) ([4475201](https://github.com/dryvist/ansible-proxmox-apps/commit/447520124003abc8b833ce24725eb5648f4dbc9c))
* **status-post:** drop the GPU generation-rate row and scale percent sparklines from 0 to 100 ([#3840](https://github.com/dryvist/ansible-proxmox-apps/issues/3840)) ([541347c](https://github.com/dryvist/ansible-proxmox-apps/commit/541347cabb2cde1e8a6eb9462818b8265cd2b19a))
* **status-stack:** send a state value on Gatus OIDC authorize probes ([#3297](https://github.com/dryvist/ansible-proxmox-apps/issues/3297)) ([02a6bdd](https://github.com/dryvist/ansible-proxmox-apps/commit/02a6bdd1e451cfbe023f77587ea68366b384a712))
* **syslog_forwarder:** close idle runner diag files and keep two days ([#3484](https://github.com/dryvist/ansible-proxmox-apps/issues/3484)) ([c20d656](https://github.com/dryvist/ansible-proxmox-apps/commit/c20d6560adf70439252fa0b4cc5c2d8574f128d8))
* **syslog_forwarder:** raise rsyslog's open-file limit on runner hosts instead of closeTimeout ([#3495](https://github.com/dryvist/ansible-proxmox-apps/issues/3495)) ([d870145](https://github.com/dryvist/ansible-proxmox-apps/commit/d870145cf167322da65d2e65fb02a750925d3b49))
* **syslog_forwarder:** stop tailing the runner diag files on docker hosts ([#3498](https://github.com/dryvist/ansible-proxmox-apps/issues/3498)) ([e991641](https://github.com/dryvist/ansible-proxmox-apps/commit/e9916415a67edadf0ffc47ba993515499ede7058))
* **tests:** pass the Hermes cron suppress period into the cribl_stream pipelines render ([#3779](https://github.com/dryvist/ansible-proxmox-apps/issues/3779)) ([16b12e6](https://github.com/dryvist/ansible-proxmox-apps/commit/16b12e65c6576b5d93994fde80e26aea1ade8c5c))
* **vikunja:** give token fields and decisions separate set_fact tasks ([#3732](https://github.com/dryvist/ansible-proxmox-apps/issues/3732)) ([6465d65](https://github.com/dryvist/ansible-proxmox-apps/commit/6465d6569fa5661c21b805b241c9ad1f53fb3bd4))
* **vikunja:** ignore tier-owned projects in the visibility check ([#3278](https://github.com/dryvist/ansible-proxmox-apps/issues/3278)) ([4c09db6](https://github.com/dryvist/ansible-proxmox-apps/commit/4c09db69d53ae674b27b57a65d2a44f3e5ddd871))
* **vikunja:** pin the v2.7.1 release zip to its published digest ([#3268](https://github.com/dryvist/ansible-proxmox-apps/issues/3268)) ([c0e95eb](https://github.com/dryvist/ansible-proxmox-apps/commit/c0e95eb217e21c79e15c754791d93bf872fb2972))
* **vikunja:** pin the v2.8.0 release zip to its published digest ([#3719](https://github.com/dryvist/ansible-proxmox-apps/issues/3719)) ([5af9e09](https://github.com/dryvist/ansible-proxmox-apps/commit/5af9e09b8b8ef94d41aab861539ab384eb0b204f))
* **vikunja:** read the tier account effective permission from the response header ([#3724](https://github.com/dryvist/ansible-proxmox-apps/issues/3724)) ([2098f17](https://github.com/dryvist/ansible-proxmox-apps/commit/2098f17d9e9cac3896906236c4a517501775281b))
* **vikunja:** read the tier's effective permission from the response header ([2098f17](https://github.com/dryvist/ansible-proxmox-apps/commit/2098f17d9e9cac3896906236c4a517501775281b))
* **vikunja:** resolve token fields and decisions in separate set_fact tasks ([6465d65](https://github.com/dryvist/ansible-proxmox-apps/commit/6465d6569fa5661c21b805b241c9ad1f53fb3bd4))
* **vikunja:** run MCP token tasks before the project-share reconciles ([#3872](https://github.com/dryvist/ansible-proxmox-apps/issues/3872)) ([fcd847d](https://github.com/dryvist/ansible-proxmox-apps/commit/fcd847d80490bb61222fdcd357baf6d45cded38d))
* **vikunja:** run read-only uri calls in check mode ([#3273](https://github.com/dryvist/ansible-proxmox-apps/issues/3273)) ([7a0545d](https://github.com/dryvist/ansible-proxmox-apps/commit/7a0545d7a3ac5a8ae86b0b85d80f97362dec0ee9))
* **vikunja:** run the Hermes token probe and refuse a write that creates an object ([#3280](https://github.com/dryvist/ansible-proxmox-apps/issues/3280)) ([6be191a](https://github.com/dryvist/ansible-proxmox-apps/commit/6be191abc909c58c61c480bae07c4a01fb7a4a86))
* **vikunja:** share the OpenHands trigger project as its owning account ([#3874](https://github.com/dryvist/ansible-proxmox-apps/issues/3874)) ([ba0ca88](https://github.com/dryvist/ansible-proxmox-apps/commit/ba0ca884c431b47d7307dea872a44c516f27bb40))
* **vikunja:** skip projects the agent tier owns in the revoke loop ([#3270](https://github.com/dryvist/ansible-proxmox-apps/issues/3270)) ([2da6556](https://github.com/dryvist/ansible-proxmox-apps/commit/2da65563e40cee2ade0fa62d1791dc971ae3afb3))
* **vikunja:** skip tier-owned projects in the permission check ([#3279](https://github.com/dryvist/ansible-proxmox-apps/issues/3279)) ([d9673ef](https://github.com/dryvist/ansible-proxmox-apps/commit/d9673ef3643ca9548f4342d8b56d1ac4bf6a2a4d))
* **vikunja:** skip tier-owned projects when revoking app-agent shares ([2da6556](https://github.com/dryvist/ansible-proxmox-apps/commit/2da65563e40cee2ade0fa62d1791dc971ae3afb3))
* **wall:** render the ClickHouse auth include before the gateway config ([#3243](https://github.com/dryvist/ansible-proxmox-apps/issues/3243)) ([bdf9b39](https://github.com/dryvist/ansible-proxmox-apps/commit/bdf9b3991ecce062f9c925314010038d020739d0))
* **zammad:** add a separate gate for the app-agent publish ([#3805](https://github.com/dryvist/ansible-proxmox-apps/issues/3805)) ([bc2a96d](https://github.com/dryvist/ansible-proxmox-apps/commit/bc2a96d0cdbed8aa61aed00519f302531971e163))
* **zammad:** name the failing bootstrap fragment without its message ([#3821](https://github.com/dryvist/ansible-proxmox-apps/issues/3821)) ([8d420bc](https://github.com/dryvist/ansible-proxmox-apps/commit/8d420bc629a767b7cf8b524e6401e902a3bd0e8d))
* **zammad:** read the agent-tier token in check mode ([#3738](https://github.com/dryvist/ansible-proxmox-apps/issues/3738)) ([83fb1d4](https://github.com/dryvist/ansible-proxmox-apps/commit/83fb1d434d0c98b6185c8a1aa1323588de021bec))
* **zammad:** release a declared API token value held by another row ([2da7d84](https://github.com/dryvist/ansible-proxmox-apps/commit/2da7d843884775e1bfd4d9f8c0d6b18441623603))
* **zammad:** skip the agent write-rights verify in check mode ([#3810](https://github.com/dryvist/ansible-proxmox-apps/issues/3810)) ([1647603](https://github.com/dryvist/ansible-proxmox-apps/commit/16476039d957e67e491b3b9f6da1e71b57be6065))
* **zammad:** skip the svc-agent-write rights verification in check mode ([1647603](https://github.com/dryvist/ansible-proxmox-apps/commit/16476039d957e67e491b3b9f6da1e71b57be6065))
* **zammad:** update the bootstrap fragment and its test ([#3832](https://github.com/dryvist/ansible-proxmox-apps/issues/3832)) ([2da7d84](https://github.com/dryvist/ansible-proxmox-apps/commit/2da7d843884775e1bfd4d9f8c0d6b18441623603))
* **zammad:** use character classes in the agent-write verify pattern ([#3845](https://github.com/dryvist/ansible-proxmox-apps/issues/3845)) ([59a7c21](https://github.com/dryvist/ansible-proxmox-apps/commit/59a7c214c92fbc7fd49ae0061ca8a1f9ba5d6dd2))
* **zammad:** verify agent-write rights through rails runner ([#3841](https://github.com/dryvist/ansible-proxmox-apps/issues/3841)) ([4796472](https://github.com/dryvist/ansible-proxmox-apps/commit/4796472ee4af2c478f39f28d1ba8fe601ea63b30))


### Performance

* **ci:** skip git collection reinstalls when the pinned ref is installed ([#3298](https://github.com/dryvist/ansible-proxmox-apps/issues/3298)) ([bdadec6](https://github.com/dryvist/ansible-proxmox-apps/commit/bdadec6566089214125f4ba3eeacdba5da4adf20))

## [5.67.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.67.1...v5.67.2) (2026-11-20)


### Bug Fixes

* **service_deadman:** auto-create off-site healthchecks checks on first ping ([cd1416a](https://github.com/dryvist/ansible-proxmox-apps/commit/cd1416a899cb643cf871f9baca05b69c3537fb9f))
* **service_deadman:** create the off-site check on its first ping ([#3800](https://github.com/dryvist/ansible-proxmox-apps/issues/3800)) ([cd1416a](https://github.com/dryvist/ansible-proxmox-apps/commit/cd1416a899cb643cf871f9baca05b69c3537fb9f))

## [5.67.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.67.0...v5.67.1) (2026-11-20)


### Bug Fixes

* **vikunja:** run MCP token tasks before the project-share reconciles ([#3872](https://github.com/dryvist/ansible-proxmox-apps/issues/3872)) ([fcd847d](https://github.com/dryvist/ansible-proxmox-apps/commit/fcd847d80490bb61222fdcd357baf6d45cded38d))

## [5.67.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.66.0...v5.67.0) (2026-11-20)


### Features

* **verify-grafana-dashboards:** assert release alert rules are loaded and summarise firing groups ([#3866](https://github.com/dryvist/ansible-proxmox-apps/issues/3866)) ([bf39ed6](https://github.com/dryvist/ansible-proxmox-apps/commit/bf39ed68ed9e301f90b143a9f4b5329f7cb8bf11))

## [5.66.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.65.0...v5.66.0) (2026-11-20)


### Features

* **vikunja:** add projects read to a token permission set ([#3857](https://github.com/dryvist/ansible-proxmox-apps/issues/3857)) ([b726270](https://github.com/dryvist/ansible-proxmox-apps/commit/b726270a255163419ef49541207463ffe9fd9aba))
* **vikunja:** grant the clerk token projects read ([b726270](https://github.com/dryvist/ansible-proxmox-apps/commit/b726270a255163419ef49541207463ffe9fd9aba))

## [5.65.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.64.1...v5.65.0) (2026-11-20)


### Features

* **status-post:** link status lines to their Grafana dashboard ([#3858](https://github.com/dryvist/ansible-proxmox-apps/issues/3858)) ([0b21562](https://github.com/dryvist/ansible-proxmox-apps/commit/0b21562e266ac41d9370aed3b4c5b9f28d4573f3))

## [5.64.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.64.0...v5.64.1) (2026-11-20)


### Bug Fixes

* **grafana_stack:** pin grafana-dashboards v1.47.1 ([#3854](https://github.com/dryvist/ansible-proxmox-apps/issues/3854)) ([d7144f7](https://github.com/dryvist/ansible-proxmox-apps/commit/d7144f77a23c32a858e029cae1b594bd50b0d9ab))

## [5.64.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.63.0...v5.64.0) (2026-11-20)


### Features

* **grafana_stack:** deploy the tracker exporter health alert from the pinned release ([#3847](https://github.com/dryvist/ansible-proxmox-apps/issues/3847)) ([746468b](https://github.com/dryvist/ansible-proxmox-apps/commit/746468bfa4948c981a155c54ff7d2c1264dc7131))


### Bug Fixes

* **zammad:** use character classes in the agent-write verify pattern ([#3845](https://github.com/dryvist/ansible-proxmox-apps/issues/3845)) ([59a7c21](https://github.com/dryvist/ansible-proxmox-apps/commit/59a7c214c92fbc7fd49ae0061ca8a1f9ba5d6dd2))

## [5.63.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.62.1...v5.63.0) (2026-11-20)


### Features

* **grafana_stack:** deploy the runner guest blocked-process alert from grafana-dashboards v1.45.1 ([#3836](https://github.com/dryvist/ansible-proxmox-apps/issues/3836)) ([f77f04b](https://github.com/dryvist/ansible-proxmox-apps/commit/f77f04b3f8798a8a475995b7fb891c6cb6bd786b))
* **object_storage:** prefix-scoped lifecycle rules; expire postgres/ noncurrent versions after 1 day ([#3829](https://github.com/dryvist/ansible-proxmox-apps/issues/3829)) ([5373934](https://github.com/dryvist/ansible-proxmox-apps/commit/5373934496affbfb6ac921e0dbd9cf803ac0b827))
* **prometheus:** keep guest blocked and running process counts ([#3833](https://github.com/dryvist/ansible-proxmox-apps/issues/3833)) ([771aaff](https://github.com/dryvist/ansible-proxmox-apps/commit/771aaff8280656c6c06804f4cf75e8154bd8044f))


### Bug Fixes

* **github_runner:** judge only installed runner units in check mode ([#3838](https://github.com/dryvist/ansible-proxmox-apps/issues/3838)) ([77f05a0](https://github.com/dryvist/ansible-proxmox-apps/commit/77f05a09c4e2607f64691afdb7ad5a051d01af46))
* **github_runner:** size docker-host pools to fit the pool-limit gate ([#3837](https://github.com/dryvist/ansible-proxmox-apps/issues/3837)) ([457be93](https://github.com/dryvist/ansible-proxmox-apps/commit/457be93eb33147af79dda887f1211c5a0774b6e7))
* **github-runner:** fit the second CI guest pools inside the capacity gate ([#3835](https://github.com/dryvist/ansible-proxmox-apps/issues/3835)) ([349a0de](https://github.com/dryvist/ansible-proxmox-apps/commit/349a0de07f99889630458e3b3d84791d692f3f79))
* **github-runner:** fit the second CI guest's pools inside the capacity gate ([349a0de](https://github.com/dryvist/ansible-proxmox-apps/commit/349a0de07f99889630458e3b3d84791d692f3f79))
* **status-post:** drop the GPU generation-rate row and scale percent sparklines from 0 to 100 ([#3840](https://github.com/dryvist/ansible-proxmox-apps/issues/3840)) ([541347c](https://github.com/dryvist/ansible-proxmox-apps/commit/541347cabb2cde1e8a6eb9462818b8265cd2b19a))
* **zammad:** verify agent-write rights through rails runner ([#3841](https://github.com/dryvist/ansible-proxmox-apps/issues/3841)) ([4796472](https://github.com/dryvist/ansible-proxmox-apps/commit/4796472ee4af2c478f39f28d1ba8fe601ea63b30))

## [5.62.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.62.0...v5.62.1) (2026-11-20)


### Bug Fixes

* **zammad:** release a declared API token value held by another row ([2da7d84](https://github.com/dryvist/ansible-proxmox-apps/commit/2da7d843884775e1bfd4d9f8c0d6b18441623603))
* **zammad:** update the bootstrap fragment and its test ([#3832](https://github.com/dryvist/ansible-proxmox-apps/issues/3832)) ([2da7d84](https://github.com/dryvist/ansible-proxmox-apps/commit/2da7d843884775e1bfd4d9f8c0d6b18441623603))

## [5.62.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.61.1...v5.62.0) (2026-11-20)


### Features

* **github-runner:** grow the review pool on the second CI guest ([#3823](https://github.com/dryvist/ansible-proxmox-apps/issues/3823)) ([1644721](https://github.com/dryvist/ansible-proxmox-apps/commit/16447212776cf1cff27138f28f4604071bd514a8))
* **inventory:** enable the tracker sql_exporter ([#3822](https://github.com/dryvist/ansible-proxmox-apps/issues/3822)) ([1595eea](https://github.com/dryvist/ansible-proxmox-apps/commit/1595eea522f972413b5fc93b4c1598b32e58e36e))
* **status-post:** add the GPU utilization post with per-series rows ([#3819](https://github.com/dryvist/ansible-proxmox-apps/issues/3819)) ([072f916](https://github.com/dryvist/ansible-proxmox-apps/commit/072f916e051f91c9183fa4806f50917432747cc8))
* **status-post:** open pull requests are green at 30 ([#3825](https://github.com/dryvist/ansible-proxmox-apps/issues/3825)) ([b6c71bd](https://github.com/dryvist/ansible-proxmox-apps/commit/b6c71bd32ab34def47b54f8ab5e5f3e5be94364c))


### Bug Fixes

* **nautobot:** let the MCP token publish run in check mode ([#3824](https://github.com/dryvist/ansible-proxmox-apps/issues/3824)) ([8c7aef6](https://github.com/dryvist/ansible-proxmox-apps/commit/8c7aef6dcf289b0efe0903caf93bc4077c170279))
* **zammad:** name the failing bootstrap fragment without its message ([#3821](https://github.com/dryvist/ansible-proxmox-apps/issues/3821)) ([8d420bc](https://github.com/dryvist/ansible-proxmox-apps/commit/8d420bc629a767b7cf8b524e6401e902a3bd0e8d))

## [5.61.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.61.0...v5.61.1) (2026-11-20)


### Bug Fixes

* **cribl_stream:** match OTEL drop prefixes without an arrow function ([#3818](https://github.com/dryvist/ansible-proxmox-apps/issues/3818)) ([6e783ff](https://github.com/dryvist/ansible-proxmox-apps/commit/6e783ffa0bc3297a3555a665008634282f3c6fac))

## [5.61.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.60.0...v5.61.0) (2026-11-20)


### Features

* **nautobot:** enable the read-only MCP token publish in inventory ([#3815](https://github.com/dryvist/ansible-proxmox-apps/issues/3815)) ([eb48260](https://github.com/dryvist/ansible-proxmox-apps/commit/eb48260908759fc500ba7e09df6517396814d9e9))


### Bug Fixes

* **postgres:** start the initial full pgBackRest backup detached under its systemd unit ([#3807](https://github.com/dryvist/ansible-proxmox-apps/issues/3807)) ([55dbc44](https://github.com/dryvist/ansible-proxmox-apps/commit/55dbc44ab9c3256393e1b8b88ef37bccd0581694))

## [5.60.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.59.1...v5.60.0) (2026-11-20)


### Features

* **cribl:** publish Hermes run outcomes as a gauge sample per run ([#3804](https://github.com/dryvist/ansible-proxmox-apps/issues/3804)) ([fbed6f8](https://github.com/dryvist/ansible-proxmox-apps/commit/fbed6f86d71c4489f9d51b14ffd346ad8d915041))
* **status-post:** add a spec-driven status post and the shared status-line renderer ([#3808](https://github.com/dryvist/ansible-proxmox-apps/issues/3808)) ([1d540f5](https://github.com/dryvist/ansible-proxmox-apps/commit/1d540f537d71952771bc9751efcb3899f4521329))
* **technitium_dns:** publish a CNAME for each guest inventory name that differs from its hostname ([#3780](https://github.com/dryvist/ansible-proxmox-apps/issues/3780)) ([df9f98a](https://github.com/dryvist/ansible-proxmox-apps/commit/df9f98a9e1b9ae146b989a0133c3cf9d67ae8f8c))
* **zammad:** gate the app-agent token publish separately and enable it ([bc2a96d](https://github.com/dryvist/ansible-proxmox-apps/commit/bc2a96d0cdbed8aa61aed00519f302531971e163))


### Bug Fixes

* **cribl:** make Suppress key expressions JavaScript template literals ([#3799](https://github.com/dryvist/ansible-proxmox-apps/issues/3799)) ([c10567d](https://github.com/dryvist/ansible-proxmox-apps/commit/c10567d58ddb979b0d0e679e57ebc0638ff45629))
* **cribl:** replace nullish operators in OTEL pipeline expressions ([#3803](https://github.com/dryvist/ansible-proxmox-apps/issues/3803)) ([9a082b2](https://github.com/dryvist/ansible-proxmox-apps/commit/9a082b2a0830248ece9b06f9a684ab2f8f4b1bcf))
* **cribl:** use the publish_metrics fields schema in metric pipelines ([#3795](https://github.com/dryvist/ansible-proxmox-apps/issues/3795)) ([9619132](https://github.com/dryvist/ansible-proxmox-apps/commit/9619132e8daa2497a69e4ed58a6da0e2623e0aa0))
* **inventory:** keep the classify guest out of the GPU engine scrape ([#3790](https://github.com/dryvist/ansible-proxmox-apps/issues/3790)) ([9552f49](https://github.com/dryvist/ansible-proxmox-apps/commit/9552f49861805acc446d5b7d88da073033c4a2e1))
* **zammad:** add a separate gate for the app-agent publish ([#3805](https://github.com/dryvist/ansible-proxmox-apps/issues/3805)) ([bc2a96d](https://github.com/dryvist/ansible-proxmox-apps/commit/bc2a96d0cdbed8aa61aed00519f302531971e163))
* **zammad:** skip the agent write-rights verify in check mode ([#3810](https://github.com/dryvist/ansible-proxmox-apps/issues/3810)) ([1647603](https://github.com/dryvist/ansible-proxmox-apps/commit/16476039d957e67e491b3b9f6da1e71b57be6065))
* **zammad:** skip the svc-agent-write rights verification in check mode ([1647603](https://github.com/dryvist/ansible-proxmox-apps/commit/16476039d957e67e491b3b9f6da1e71b57be6065))

## [5.59.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.59.0...v5.59.1) (2026-11-20)


### Bug Fixes

* **site:** keep the PR reconcile inputs from the env document ([#3793](https://github.com/dryvist/ansible-proxmox-apps/issues/3793)) ([482950a](https://github.com/dryvist/ansible-proxmox-apps/commit/482950ad3e00e2198a51b5d0d471f113a7e97393))

## [5.59.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.58.0...v5.59.0) (2026-11-20)


### Features

* **cribl:** publish the Hermes cron job profile gauge ([#3783](https://github.com/dryvist/ansible-proxmox-apps/issues/3783)) ([33e91d7](https://github.com/dryvist/ansible-proxmox-apps/commit/33e91d7d02613d605a9bbfcfc1caf6d6702112b2))
* **prometheus_stack:** add the tracker sql_exporter and read-only Postgres logins ([#3773](https://github.com/dryvist/ansible-proxmox-apps/issues/3773)) ([367d869](https://github.com/dryvist/ansible-proxmox-apps/commit/367d8694b30164cfe989f28d442d830a2cf3cd41))


### Bug Fixes

* **cribl:** publish the Hermes cron run counter ([#3785](https://github.com/dryvist/ansible-proxmox-apps/issues/3785)) ([5f867dd](https://github.com/dryvist/ansible-proxmox-apps/commit/5f867dd61e37be3219792e75be32c787503cbeae))
* **postgres:** accept a complete pgBackRest credential record ([#3786](https://github.com/dryvist/ansible-proxmox-apps/issues/3786)) ([c67c974](https://github.com/dryvist/ansible-proxmox-apps/commit/c67c97483a1f38ff34982a1fa36726a03c2f6c55))

## [5.58.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.57.0...v5.58.0) (2026-11-20)


### Features

* **cribl:** count Hermes cron runs as VictoriaMetrics metrics ([#3771](https://github.com/dryvist/ansible-proxmox-apps/issues/3771)) ([c93f862](https://github.com/dryvist/ansible-proxmox-apps/commit/c93f862904557b274d74280d887950a41725dfc8))


### Bug Fixes

* **molecule:** sign postgres_patroni test certificates one node at a time ([#3782](https://github.com/dryvist/ansible-proxmox-apps/issues/3782)) ([aae6478](https://github.com/dryvist/ansible-proxmox-apps/commit/aae6478c02d7cc92d6426ccd623ab4b44e8e0808))
* **tests:** pass the Hermes cron suppress period into the cribl_stream pipelines render ([#3779](https://github.com/dryvist/ansible-proxmox-apps/issues/3779)) ([16b12e6](https://github.com/dryvist/ansible-proxmox-apps/commit/16b12e65c6576b5d93994fde80e26aea1ade8c5c))

## [5.57.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.56.0...v5.57.0) (2026-11-20)


### Features

* **ci:** replace the CI Fix caller with a dispatch-only OpenHands caller ([#3764](https://github.com/dryvist/ansible-proxmox-apps/issues/3764)) ([8929598](https://github.com/dryvist/ansible-proxmox-apps/commit/8929598b629e9a72affb6a7bcb22d4c82abf3db0))


### Bug Fixes

* **postgres:** fail the converge when the pgBackRest credential is unreadable ([#3766](https://github.com/dryvist/ansible-proxmox-apps/issues/3766)) ([dad5ad9](https://github.com/dryvist/ansible-proxmox-apps/commit/dad5ad934e2bce7262e72691beef155b388cf298))

## [5.56.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.55.0...v5.56.0) (2026-11-17)


### Features

* **vikunja:** drop delete actions from the write tier token ([#3762](https://github.com/dryvist/ansible-proxmox-apps/issues/3762)) ([9e23abc](https://github.com/dryvist/ansible-proxmox-apps/commit/9e23abc97b78bcb4e84d2399ff2353d301a3d357))

## [5.55.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.54.0...v5.55.0) (2026-11-17)


### Features

* **postgres:** read the pgBackRest bucket name from the credential store ([#3759](https://github.com/dryvist/ansible-proxmox-apps/issues/3759)) ([18b60b3](https://github.com/dryvist/ansible-proxmox-apps/commit/18b60b3625c14a5ad25ee256de31804c0c177ac0))

## [5.54.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.53.1...v5.54.0) (2026-11-16)


### Features

* **agent:** autonomous opencode-local run j-3e12e6443b917d1d ([#3746](https://github.com/dryvist/ansible-proxmox-apps/issues/3746)) ([5b6b4f7](https://github.com/dryvist/ansible-proxmox-apps/commit/5b6b4f7b1717832632a164fd4b9fe8fb618432e8))
* **agent:** autonomous opencode-local run j-445128b0f9421751 ([#3747](https://github.com/dryvist/ansible-proxmox-apps/issues/3747)) ([97a2433](https://github.com/dryvist/ansible-proxmox-apps/commit/97a2433f112cf94af0e5c25832a37cccbfd1d43e))
* **agent:** autonomous opencode-local run j-dcafeb02718407f0 ([#3749](https://github.com/dryvist/ansible-proxmox-apps/issues/3749)) ([d2664d1](https://github.com/dryvist/ansible-proxmox-apps/commit/d2664d174e7a4187b2d64229829468d11b17a98f))
* **agent:** opencode-local run j-3e12e6443b917d1d ([5b6b4f7](https://github.com/dryvist/ansible-proxmox-apps/commit/5b6b4f7b1717832632a164fd4b9fe8fb618432e8))
* **agent:** opencode-local run j-445128b0f9421751 ([97a2433](https://github.com/dryvist/ansible-proxmox-apps/commit/97a2433f112cf94af0e5c25832a37cccbfd1d43e))
* **agent:** opencode-local run j-dcafeb02718407f0 ([d2664d1](https://github.com/dryvist/ansible-proxmox-apps/commit/d2664d174e7a4187b2d64229829468d11b17a98f))
* **object_storage:** set the RustFS drive timeout profile ([#3741](https://github.com/dryvist/ansible-proxmox-apps/issues/3741)) ([8b58131](https://github.com/dryvist/ansible-proxmox-apps/commit/8b58131d16b03934084a2aa354c4e6e172b42302))
* **postgres:** manage max_connections and shared_buffers ([#3739](https://github.com/dryvist/ansible-proxmox-apps/issues/3739)) ([3e992ae](https://github.com/dryvist/ansible-proxmox-apps/commit/3e992ae6f1fd7c8c7dccdc8f571465e21de59946))
* **vikunja:** add selectors for the token loop and the OpenHands trigger ([#3729](https://github.com/dryvist/ansible-proxmox-apps/issues/3729)) ([9d119c9](https://github.com/dryvist/ansible-proxmox-apps/commit/9d119c91d708981b5c8893ff907832ccb8e8ffb5))


### Bug Fixes

* **vikunja:** give token fields and decisions separate set_fact tasks ([#3732](https://github.com/dryvist/ansible-proxmox-apps/issues/3732)) ([6465d65](https://github.com/dryvist/ansible-proxmox-apps/commit/6465d6569fa5661c21b805b241c9ad1f53fb3bd4))
* **vikunja:** read the tier account effective permission from the response header ([#3724](https://github.com/dryvist/ansible-proxmox-apps/issues/3724)) ([2098f17](https://github.com/dryvist/ansible-proxmox-apps/commit/2098f17d9e9cac3896906236c4a517501775281b))
* **vikunja:** read the tier's effective permission from the response header ([2098f17](https://github.com/dryvist/ansible-proxmox-apps/commit/2098f17d9e9cac3896906236c4a517501775281b))
* **vikunja:** resolve token fields and decisions in separate set_fact tasks ([6465d65](https://github.com/dryvist/ansible-proxmox-apps/commit/6465d6569fa5661c21b805b241c9ad1f53fb3bd4))
* **zammad:** read the agent-tier token in check mode ([#3738](https://github.com/dryvist/ansible-proxmox-apps/issues/3738)) ([83fb1d4](https://github.com/dryvist/ansible-proxmox-apps/commit/83fb1d434d0c98b6185c8a1aa1323588de021bec))

## [5.53.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.53.0...v5.53.1) (2026-11-16)


### Bug Fixes

* **vikunja:** pin the v2.8.0 release zip to its published digest ([#3719](https://github.com/dryvist/ansible-proxmox-apps/issues/3719)) ([5af9e09](https://github.com/dryvist/ansible-proxmox-apps/commit/5af9e09b8b8ef94d41aab861539ab384eb0b204f))

## [5.53.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.52.0...v5.53.0) (2026-11-16)


### Features

* **openhands:** resolve CI-fix agent profiles by name ([#3712](https://github.com/dryvist/ansible-proxmox-apps/issues/3712)) ([7ceb2da](https://github.com/dryvist/ansible-proxmox-apps/commit/7ceb2da5a56dbaa4e9d977f4b0014b1cf6a08ddb))
* **vikunja:** let the clerk add labels, relations and comments ([#3713](https://github.com/dryvist/ansible-proxmox-apps/issues/3713)) ([0a2d496](https://github.com/dryvist/ansible-proxmox-apps/commit/0a2d496167da1fa30d8a91ca41d6fc96bfa23f56))


### Bug Fixes

* **deps:** update prometheus-homelab-rules digest to 5dea2df ([#3715](https://github.com/dryvist/ansible-proxmox-apps/issues/3715)) ([dc978c0](https://github.com/dryvist/ansible-proxmox-apps/commit/dc978c019fe82764b7f02a5bec3f51c7330f6fc6))

## [5.52.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.51.0...v5.52.0) (2026-11-16)


### Features

* **openhands:** load the CI-fix event automations through the automation API ([#3708](https://github.com/dryvist/ansible-proxmox-apps/issues/3708)) ([c76595e](https://github.com/dryvist/ansible-proxmox-apps/commit/c76595e5990dae5f51aaa1b0a61e69aa0fe05985))

## [5.51.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.50.1...v5.51.0) (2026-11-16)


### Features

* **agent-sandbox:** supply the dispatcher repository owner allowlist ([#3702](https://github.com/dryvist/ansible-proxmox-apps/issues/3702)) ([792faad](https://github.com/dryvist/ansible-proxmox-apps/commit/792faad952e974ba12e5ac9885b9bd0f83fd7c46))
* **agent:** zcode run j-f8051577f4575bf2 ([e819779](https://github.com/dryvist/ansible-proxmox-apps/commit/e819779657a3261684a8c99fbad2138dfa203b2f))
* **zammad:** seed the webhooks and triggers through the bootstrap ([#3687](https://github.com/dryvist/ansible-proxmox-apps/issues/3687)) ([e819779](https://github.com/dryvist/ansible-proxmox-apps/commit/e819779657a3261684a8c99fbad2138dfa203b2f))


### Bug Fixes

* **devpi_server:** install sudo for the service-user init step ([#3701](https://github.com/dryvist/ansible-proxmox-apps/issues/3701)) ([ba75e1d](https://github.com/dryvist/ansible-proxmox-apps/commit/ba75e1d4608dfef31f16faef4d4d62615310bdce))
* **pr-status-post:** name each accelerator lane and print whole percents ([#3704](https://github.com/dryvist/ansible-proxmox-apps/issues/3704)) ([9f80512](https://github.com/dryvist/ansible-proxmox-apps/commit/9f805123ec14f9874bc227e97b1fb0094b9d452b))

## [5.50.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.50.0...v5.50.1) (2026-11-15)


### Bug Fixes

* **devpi_server:** install python3-packaging for the pip task ([#3697](https://github.com/dryvist/ansible-proxmox-apps/issues/3697)) ([6a4436f](https://github.com/dryvist/ansible-proxmox-apps/commit/6a4436ffdde38def2f35aac33a4d6ef8c85ae64d))

## [5.50.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.49.1...v5.50.0) (2026-11-15)


### Features

* **openhands:** pin the automation service to 1.32.1 and the agent server to 1.62.0 ([#3690](https://github.com/dryvist/ansible-proxmox-apps/issues/3690)) ([9063c26](https://github.com/dryvist/ansible-proxmox-apps/commit/9063c261dfd02fa55c7c2b7d35983db11b580032))


### Bug Fixes

* mint the status post read token with pull request read ([#3688](https://github.com/dryvist/ansible-proxmox-apps/issues/3688)) ([0569cf8](https://github.com/dryvist/ansible-proxmox-apps/commit/0569cf8e2fd489063bb962210375001cb672679a))
* **ntfy_docker:** drop the hermes-all topic and name the ext-notify webhook leaf ([#3685](https://github.com/dryvist/ansible-proxmox-apps/issues/3685)) ([49f8659](https://github.com/dryvist/ansible-proxmox-apps/commit/49f86591606bfd830133600c55cfb08cc8e4b162))

## [5.49.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.49.0...v5.49.1) (2026-11-15)


### Bug Fixes

* **deps:** pin ansible-secrets-management v0.113.0 ([#3679](https://github.com/dryvist/ansible-proxmox-apps/issues/3679)) ([da9e459](https://github.com/dryvist/ansible-proxmox-apps/commit/da9e459d639b5270eeb38452a9a9df801d98f360))

## [5.49.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.48.0...v5.49.0) (2026-11-15)


### Features

* **agent:** zcode run j-3571419a34e04552 ([ba4a4c4](https://github.com/dryvist/ansible-proxmox-apps/commit/ba4a4c486751bc658007949f2d2c365348b684c8))


### Bug Fixes

* **agent_sandbox:** read the CI resolver workbook repository from the environment ([#3673](https://github.com/dryvist/ansible-proxmox-apps/issues/3673)) ([171534c](https://github.com/dryvist/ansible-proxmox-apps/commit/171534c8bc03d3676c4d27726cab8e86ee264c80))
* **agent_sandbox:** read the repository list variable from the environment ([#3675](https://github.com/dryvist/ansible-proxmox-apps/issues/3675)) ([ba4a4c4](https://github.com/dryvist/ansible-proxmox-apps/commit/ba4a4c486751bc658007949f2d2c365348b684c8))
* **github_runner:** gather the capacity facts the pool gate reads ([#3671](https://github.com/dryvist/ansible-proxmox-apps/issues/3671)) ([27dc13c](https://github.com/dryvist/ansible-proxmox-apps/commit/27dc13c1a09c66b81b90bac0aa27c5f7683a0767))
* **grafana_stack:** repeat critical alert notifications every 24h ([#3674](https://github.com/dryvist/ansible-proxmox-apps/issues/3674)) ([4d96150](https://github.com/dryvist/ansible-proxmox-apps/commit/4d9615047e5a094d4cd90fa48130380598a9b2b8))

## [5.48.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.47.2...v5.48.0) (2026-11-15)


### Features

* **agent_sandbox:** move to nix-agent-sandbox 1.23.0 ([#3668](https://github.com/dryvist/ansible-proxmox-apps/issues/3668)) ([e6621c6](https://github.com/dryvist/ansible-proxmox-apps/commit/e6621c615bebca9a1182a79061947768d6186ab0))

## [5.47.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.47.1...v5.47.2) (2026-11-14)


### Bug Fixes

* **deps:** resolve homelab-contracts from jpe-ansible ([#3664](https://github.com/dryvist/ansible-proxmox-apps/issues/3664)) ([02da2bd](https://github.com/dryvist/ansible-proxmox-apps/commit/02da2bd8e0fd025eb2fb53ab100a54c846cc32f0))

## [5.47.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.47.0...v5.47.1) (2026-11-14)


### Bug Fixes

* **agent_sandbox:** pin the CI resolver checksum for the current source commit ([#3660](https://github.com/dryvist/ansible-proxmox-apps/issues/3660)) ([01922ea](https://github.com/dryvist/ansible-proxmox-apps/commit/01922eaa2168d34c566692c99635e9d5b0beaa45))

## [5.47.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.46.0...v5.47.0) (2026-11-14)


### Features

* **agent_sandbox:** move to nix-agent-sandbox 1.22.0 ([#3654](https://github.com/dryvist/ansible-proxmox-apps/issues/3654)) ([b84b922](https://github.com/dryvist/ansible-proxmox-apps/commit/b84b922648e7392ea574107f4145a4d3db1b77d4))


### Bug Fixes

* **github_runner:** initialise the capacity demand list ([#3656](https://github.com/dryvist/ansible-proxmox-apps/issues/3656)) ([d6c53df](https://github.com/dryvist/ansible-proxmox-apps/commit/d6c53df4e4d067ab18b68e65a65f3aaca84c9e28))
* **github_runner:** let the capacity check pass on a host with no pools ([d6c53df](https://github.com/dryvist/ansible-proxmox-apps/commit/d6c53df4e4d067ab18b68e65a65f3aaca84c9e28))

## [5.46.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.45.0...v5.46.0) (2026-11-14)


### Features

* **github_runner:** allow per-pool limits and add an optional heavy pool ([#3652](https://github.com/dryvist/ansible-proxmox-apps/issues/3652)) ([cd2734a](https://github.com/dryvist/ansible-proxmox-apps/commit/cd2734ab065799e88e17cbfdf1272c6e91c4709b))

## [5.45.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.44.0...v5.45.0) (2026-11-14)


### Features

* **agent:** zcode run j-2cd02453b848d35c ([990dbfb](https://github.com/dryvist/ansible-proxmox-apps/commit/990dbfbb78f9c4b18b6fe47313df14fc9fdee4bb))
* **agent:** zcode run j-634122db7906fdf7 ([da81e83](https://github.com/dryvist/ansible-proxmox-apps/commit/da81e83a5462451ce64bdc25414b7142a6938349))
* **agent:** zcode run j-c233c1bec1dbab4b ([1f7f061](https://github.com/dryvist/ansible-proxmox-apps/commit/1f7f0611be5504a0e14a2e3c453479bb60a11754))
* **agent:** zcode run j-c5c9488903a50967 ([04f87d7](https://github.com/dryvist/ansible-proxmox-apps/commit/04f87d747a236c790132a4d3995f232d3c116095))
* **playbooks:** add the pull-request reconcile dispatch playbook ([#3641](https://github.com/dryvist/ansible-proxmox-apps/issues/3641)) ([da81e83](https://github.com/dryvist/ansible-proxmox-apps/commit/da81e83a5462451ce64bdc25414b7142a6938349))
* **playbooks:** add the pull-request status post playbook ([#3644](https://github.com/dryvist/ansible-proxmox-apps/issues/3644)) ([692f777](https://github.com/dryvist/ansible-proxmox-apps/commit/692f777267ab669739fb3bec0e98d01ed22f4cef))
* **prometheus_stack:** add quota window and reset gauges behind a flag ([#3642](https://github.com/dryvist/ansible-proxmox-apps/issues/3642)) ([990dbfb](https://github.com/dryvist/ansible-proxmox-apps/commit/990dbfbb78f9c4b18b6fe47313df14fc9fdee4bb))


### Bug Fixes

* **agent_sandbox:** read the web image repository from the environment ([#3638](https://github.com/dryvist/ansible-proxmox-apps/issues/3638)) ([04f87d7](https://github.com/dryvist/ansible-proxmox-apps/commit/04f87d747a236c790132a4d3995f232d3c116095))
* **gatus:** check the Dify health endpoint ([#3646](https://github.com/dryvist/ansible-proxmox-apps/issues/3646)) ([1f7f061](https://github.com/dryvist/ansible-proxmox-apps/commit/1f7f0611be5504a0e14a2e3c453479bb60a11754))

## [5.44.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.43.0...v5.44.0) (2026-11-14)


### Features

* **prometheus:** keep declared serving metrics and the textfile error signal on guest scrapes ([#3635](https://github.com/dryvist/ansible-proxmox-apps/issues/3635)) ([7cc3ba1](https://github.com/dryvist/ansible-proxmox-apps/commit/7cc3ba1ea83a820735dc3460f65761cc1ab0a3f9))

## [5.43.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.42.1...v5.43.0) (2026-11-14)


### Features

* **github_runner:** per-owner registration token paths for review pools ([#3610](https://github.com/dryvist/ansible-proxmox-apps/issues/3610)) ([df0827a](https://github.com/dryvist/ansible-proxmox-apps/commit/df0827aa4731851b9c2db719bb5e39c62a6dec60))
* **github_runner:** read review runner pools from the env document ([#3605](https://github.com/dryvist/ansible-proxmox-apps/issues/3605)) ([f3db1b6](https://github.com/dryvist/ansible-proxmox-apps/commit/f3db1b6bdbc43ce7bb97b0bc5c3083d7502337c3))
* **openhands:** enable the service on the openhands host ([5336447](https://github.com/dryvist/ansible-proxmox-apps/commit/5336447344f2c5e189edadd9ecd51ee76d20aba8))
* **openhands:** turn on the OpenHands service ([#3602](https://github.com/dryvist/ansible-proxmox-apps/issues/3602)) ([5336447](https://github.com/dryvist/ansible-proxmox-apps/commit/5336447344f2c5e189edadd9ecd51ee76d20aba8))
* **prometheus_stack:** ZCode quota through json_exporter ([#3598](https://github.com/dryvist/ansible-proxmox-apps/issues/3598)) ([bf9d185](https://github.com/dryvist/ansible-proxmox-apps/commit/bf9d185f76165aa8a9b4851787b5e8d4c66c2b45))
* **vikunja:** add the task clerk service user ([#3606](https://github.com/dryvist/ansible-proxmox-apps/issues/3606)) ([16a7a66](https://github.com/dryvist/ansible-proxmox-apps/commit/16a7a66e9d36609e475f2b8df6afc52e9da09447))


### Bug Fixes

* **agent_sandbox:** skip the result bundle when the job branch has no new commits ([#3609](https://github.com/dryvist/ansible-proxmox-apps/issues/3609)) ([aef8a16](https://github.com/dryvist/ansible-proxmox-apps/commit/aef8a1627c53662a12568b22d1f5f9e7b80604fe))
* **inventory:** use the keystone webhook key for platform alerts ([#3600](https://github.com/dryvist/ansible-proxmox-apps/issues/3600)) ([fa125b9](https://github.com/dryvist/ansible-proxmox-apps/commit/fa125b95607c8928a74fe7610e87822a7ff5125e))
* **openhands:** skip the Node.js runtime when check mode only previews its directory ([#3603](https://github.com/dryvist/ansible-proxmox-apps/issues/3603)) ([634cacf](https://github.com/dryvist/ansible-proxmox-apps/commit/634cacf3caca07274e195e0e04519f579d9a756e))
* **raw_cache:** name the syslog tags with underscores ([#3619](https://github.com/dryvist/ansible-proxmox-apps/issues/3619)) ([ada534b](https://github.com/dryvist/ansible-proxmox-apps/commit/ada534bd32318eb279eb327b6bc2bb5b1e0d457c))
* **raw_cache:** own the cache directory as the nginx worker user ([#3622](https://github.com/dryvist/ansible-proxmox-apps/issues/3622)) ([ce75391](https://github.com/dryvist/ansible-proxmox-apps/commit/ce753918d36508c967f5d5543e2cbe50b7dacbbf))
* **raw_cache:** run the nginx key inspection in check mode ([#3620](https://github.com/dryvist/ansible-proxmox-apps/issues/3620)) ([ebf2dcb](https://github.com/dryvist/ansible-proxmox-apps/commit/ebf2dcb6b3152fd5b4158663b5eacae6231b0380))
* **raw_cache:** set the upstream certificate verify depth ([#3626](https://github.com/dryvist/ansible-proxmox-apps/issues/3626)) ([7bf6058](https://github.com/dryvist/ansible-proxmox-apps/commit/7bf605891da6398397459a9eabbf4229c27ff020))
* **raw_cache:** size the proxy buffers for release redirects ([#3621](https://github.com/dryvist/ansible-proxmox-apps/issues/3621)) ([51cd606](https://github.com/dryvist/ansible-proxmox-apps/commit/51cd606d7ac242ae996cc13d0aa7586cd74fa5ae))
* **raw_cache:** take the listen port from the published constants ([#3618](https://github.com/dryvist/ansible-proxmox-apps/issues/3618)) ([4b58cf6](https://github.com/dryvist/ansible-proxmox-apps/commit/4b58cf6f7e205def72cf1b3001dadf4632994fe0))
* **raw_cache:** use valid syslog tags in the nginx config ([ada534b](https://github.com/dryvist/ansible-proxmox-apps/commit/ada534bd32318eb279eb327b6bc2bb5b1e0d457c))
* **site:** keep the *_SECRET_ID_CIDR, *_CIDR and *_CIDRS keys in the platform env filter ([#3571](https://github.com/dryvist/ansible-proxmox-apps/issues/3571)) ([5f9d917](https://github.com/dryvist/ansible-proxmox-apps/commit/5f9d9175ed02a22182d4e9a9b214ff422732ce0d))

## [5.42.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.42.0...v5.42.1) (2026-11-12)


### Bug Fixes

* **github_actions_exporter:** runner-group org source, verify play become, skip message ([#3591](https://github.com/dryvist/ansible-proxmox-apps/issues/3591)) ([bfc1ba6](https://github.com/dryvist/ansible-proxmox-apps/commit/bfc1ba675c5502e1c2d00281dcdf5512082fd0e3))

## [5.42.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.41.0...v5.42.0) (2026-11-12)


### Features

* **github_actions_exporter:** export the Actions runner queue ([#3582](https://github.com/dryvist/ansible-proxmox-apps/issues/3582)) ([c8f1d89](https://github.com/dryvist/ansible-proxmox-apps/commit/c8f1d898585624da761a8c4cdc925d8aee1e05e4))


### Bug Fixes

* **apt_recovery:** repair broken dependencies with apt state fixed ([#3579](https://github.com/dryvist/ansible-proxmox-apps/issues/3579)) ([85b0d45](https://github.com/dryvist/ansible-proxmox-apps/commit/85b0d451ba9e1772047c3a1483f298efc3f099bd))
* **apt_recovery:** run package-free fix-broken repair ([#3580](https://github.com/dryvist/ansible-proxmox-apps/issues/3580)) ([182eb66](https://github.com/dryvist/ansible-proxmox-apps/commit/182eb662be6e5c7495d53904550570cbcb325d27))
* **deps:** pin ansible-secrets-management to v0.97.0 ([#3577](https://github.com/dryvist/ansible-proxmox-apps/issues/3577)) ([8b1673b](https://github.com/dryvist/ansible-proxmox-apps/commit/8b1673b466b460641e879613cc5668896f414e0a))

## [5.41.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.40.0...v5.41.0) (2026-11-12)


### Features

* **agent_sandbox:** move to nix-agent-sandbox 1.19.2 ([#3561](https://github.com/dryvist/ansible-proxmox-apps/issues/3561)) ([730adf6](https://github.com/dryvist/ansible-proxmox-apps/commit/730adf6dde4d6b1ee6fb254df88a84895000b19b))
* **git-mirror:** refresh the mirrors every five minutes ([#3549](https://github.com/dryvist/ansible-proxmox-apps/issues/3549)) ([4b6e82c](https://github.com/dryvist/ansible-proxmox-apps/commit/4b6e82c25270affe80fdf6c231803abe434f1a58))
* **grafana_stack:** add read-only vmauth quota route ([#3564](https://github.com/dryvist/ansible-proxmox-apps/issues/3564)) ([1b4eb7e](https://github.com/dryvist/ansible-proxmox-apps/commit/1b4eb7e91d06c5f9303c800b5fa3364953e35af6))
* **grafana_stack:** read vmauth tokens from the OpenBao bucket and add a writer route ([#3566](https://github.com/dryvist/ansible-proxmox-apps/issues/3566)) ([d119212](https://github.com/dryvist/ansible-proxmox-apps/commit/d1192127ce7abd2bd8f2c5f356bbfd183889134a))
* **openhands:** add an OpenBao Agent unit for the launcher ([#3557](https://github.com/dryvist/ansible-proxmox-apps/issues/3557)) ([3673d3b](https://github.com/dryvist/ansible-proxmox-apps/commit/3673d3b02cbd811ab1461a813ade414f68404373))
* **openhands:** run Agent Canvas as one launcher unit ([#3556](https://github.com/dryvist/ansible-proxmox-apps/issues/3556)) ([5a851af](https://github.com/dryvist/ansible-proxmox-apps/commit/5a851af8e3e8289f2a9004592ab743810d5fa3fa))
* **zammad:** start the zammad-triage agent on high-priority tickets ([#3551](https://github.com/dryvist/ansible-proxmox-apps/issues/3551)) ([4c7e71c](https://github.com/dryvist/ansible-proxmox-apps/commit/4c7e71c765d20db5395ac9ce3e0071b398d5b0d6))


### Bug Fixes

* **inventory:** add host variables with a pinned host key ([#3555](https://github.com/dryvist/ansible-proxmox-apps/issues/3555)) ([00961a6](https://github.com/dryvist/ansible-proxmox-apps/commit/00961a61861f2f089d1fde3a569f749e3d27ab95))
* **nautobot:** load the nautobot role defaults in the service-token playbook ([#3563](https://github.com/dryvist/ansible-proxmox-apps/issues/3563)) ([eaab3fc](https://github.com/dryvist/ansible-proxmox-apps/commit/eaab3fc9afa44020f8a8eefa65cd2f9bc078b9bd))
* **ntfy:** remove the hermes-alerts topic ([#3574](https://github.com/dryvist/ansible-proxmox-apps/issues/3574)) ([0de8a3b](https://github.com/dryvist/ansible-proxmox-apps/commit/0de8a3b893b7e8059393c36f4526759a1358e0b1))
* **scripts:** set the macOS fork-safety variable for Ansible runs ([#3562](https://github.com/dryvist/ansible-proxmox-apps/issues/3562)) ([ae04564](https://github.com/dryvist/ansible-proxmox-apps/commit/ae045648244d585ed4dcb3e1661728e3fdf3ba52))

## [5.40.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.39.0...v5.40.0) (2026-11-09)


### Features

* **agent:** autonomous opencode-local run j-55c0a2b87ca1b5c8 ([#3543](https://github.com/dryvist/ansible-proxmox-apps/issues/3543)) ([4cfc9eb](https://github.com/dryvist/ansible-proxmox-apps/commit/4cfc9ebdd825c752718af666b46efb7545676524))
* **agent:** autonomous opencode-local run j-681e3d16ccf420af ([#3545](https://github.com/dryvist/ansible-proxmox-apps/issues/3545)) ([9e486bd](https://github.com/dryvist/ansible-proxmox-apps/commit/9e486bdcdb76c5c0d25072685a5ddb73e2517bd1))
* **agent:** autonomous zcode run j-97296147d77caaa2 ([#3547](https://github.com/dryvist/ansible-proxmox-apps/issues/3547)) ([0f61191](https://github.com/dryvist/ansible-proxmox-apps/commit/0f61191c3cb23cec4cae519ede9a95b944e593f2))
* **agent:** opencode-local run j-681e3d16ccf420af ([9e486bd](https://github.com/dryvist/ansible-proxmox-apps/commit/9e486bdcdb76c5c0d25072685a5ddb73e2517bd1))
* **agent:** zcode run j-97296147d77caaa2 ([0f61191](https://github.com/dryvist/ansible-proxmox-apps/commit/0f61191c3cb23cec4cae519ede9a95b944e593f2))

## [5.39.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.38.0...v5.39.0) (2026-11-09)


### Features

* **agent:** autonomous zcode run j-94a78340bb65e879 ([#3540](https://github.com/dryvist/ansible-proxmox-apps/issues/3540)) ([8d70406](https://github.com/dryvist/ansible-proxmox-apps/commit/8d70406c4e07fa19372a6439f8cafdff56bd7e66))
* **agent:** zcode run j-94a78340bb65e879 ([8d70406](https://github.com/dryvist/ansible-proxmox-apps/commit/8d70406c4e07fa19372a6439f8cafdff56bd7e66))

## [5.38.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.37.0...v5.38.0) (2026-11-09)


### Features

* **agent_sandbox:** move to nix-agent-sandbox 1.18.0 and pass the opencode-local limits ([#3536](https://github.com/dryvist/ansible-proxmox-apps/issues/3536)) ([fb2b2a2](https://github.com/dryvist/ansible-proxmox-apps/commit/fb2b2a2620ac4af9984c1ce0d2da51c6801a9719))
* **agent:** opencode-local run j-a28a9c72d9b8e0aa ([fb2b2a2](https://github.com/dryvist/ansible-proxmox-apps/commit/fb2b2a2620ac4af9984c1ce0d2da51c6801a9719))

## [5.37.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.36.1...v5.37.0) (2026-11-09)


### Features

* **agent:** opencode-local run j-cb649e3a5d09a244 ([37ff6a6](https://github.com/dryvist/ansible-proxmox-apps/commit/37ff6a65a3c2c9c56333c6d165843f9b5a9160d6))


### Bug Fixes

* **agent_sandbox:** let dispatcher jobs publish on the sandbox host ([#3530](https://github.com/dryvist/ansible-proxmox-apps/issues/3530)) ([27d7142](https://github.com/dryvist/ansible-proxmox-apps/commit/27d71427bd4c62d3a3f95f9b589114d2d5a24d7e))
* **agent_sandbox:** pull compose images in a bounded task before compose up ([#3532](https://github.com/dryvist/ansible-proxmox-apps/issues/3532)) ([37ff6a6](https://github.com/dryvist/ansible-proxmox-apps/commit/37ff6a65a3c2c9c56333c6d165843f9b5a9160d6))

## [5.36.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.36.0...v5.36.1) (2026-11-09)


### Bug Fixes

* **slack:** move Slack secrets under secrets-external/slack ([#3466](https://github.com/dryvist/ansible-proxmox-apps/issues/3466)) ([804325a](https://github.com/dryvist/ansible-proxmox-apps/commit/804325a71e06c12f61d506cb609fed3b1eaf603e))

## [5.36.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.35.0...v5.36.0) (2026-11-09)


### Features

* **prometheus:** scrape the per-dataset ZFS exporter on the Proxmox nodes ([#3513](https://github.com/dryvist/ansible-proxmox-apps/issues/3513)) ([9b8118c](https://github.com/dryvist/ansible-proxmox-apps/commit/9b8118c5bea576ac5e604e0183f47b141061e4a8))

## [5.35.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.34.2...v5.35.0) (2026-11-09)


### Features

* **prometheus:** scrape the 4080 small-model engine ([#3518](https://github.com/dryvist/ansible-proxmox-apps/issues/3518)) ([8b69c4c](https://github.com/dryvist/ansible-proxmox-apps/commit/8b69c4c9ad4fd37998883ef459c1053096ac5183))

## [5.34.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.34.1...v5.34.2) (2026-11-09)


### Bug Fixes

* **deps:** update the nix-agent-sandbox agent image to v1.15.0 ([#3519](https://github.com/dryvist/ansible-proxmox-apps/issues/3519)) ([2654800](https://github.com/dryvist/ansible-proxmox-apps/commit/26548009a4d617bbe218d46685c7153fc6abc5ab))

## [5.34.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.34.0...v5.34.1) (2026-11-09)


### Bug Fixes

* **roles:** give release downloads a 60 s timeout ([#3502](https://github.com/dryvist/ansible-proxmox-apps/issues/3502)) ([4e37f30](https://github.com/dryvist/ansible-proxmox-apps/commit/4e37f3053061c61baa85b2ab2193471c092d8630))

## [5.34.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.33.3...v5.34.0) (2026-11-09)


### Features

* **technitium_dns:** add a forced Log Exporter re-save to reload a stalled export ([#3506](https://github.com/dryvist/ansible-proxmox-apps/issues/3506)) ([82146b1](https://github.com/dryvist/ansible-proxmox-apps/commit/82146b13e0105e8c313e56ec7172ae31d2bed434))

## [5.33.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.33.2...v5.33.3) (2026-11-09)


### Bug Fixes

* **agent_sandbox:** keep job credentials valid for the whole job runtime ([#3488](https://github.com/dryvist/ansible-proxmox-apps/issues/3488)) ([d232c24](https://github.com/dryvist/ansible-proxmox-apps/commit/d232c243d9a93c4af5713b0442f258bb9f02c2f6))
* **syslog_forwarder:** raise rsyslog's open-file limit on runner hosts instead of closeTimeout ([#3495](https://github.com/dryvist/ansible-proxmox-apps/issues/3495)) ([d870145](https://github.com/dryvist/ansible-proxmox-apps/commit/d870145cf167322da65d2e65fb02a750925d3b49))
* **syslog_forwarder:** stop tailing the runner diag files on docker hosts ([#3498](https://github.com/dryvist/ansible-proxmox-apps/issues/3498)) ([e991641](https://github.com/dryvist/ansible-proxmox-apps/commit/e9916415a67edadf0ffc47ba993515499ede7058))

## [5.33.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.33.1...v5.33.2) (2026-11-09)


### Bug Fixes

* **syslog_forwarder:** close idle runner diag files and keep two days ([#3484](https://github.com/dryvist/ansible-proxmox-apps/issues/3484)) ([c20d656](https://github.com/dryvist/ansible-proxmox-apps/commit/c20d6560adf70439252fa0b4cc5c2d8574f128d8))

## [5.33.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.33.0...v5.33.1) (2026-11-09)


### Bug Fixes

* **grafana_stack:** write provisioning files before the stack restart and health check ([#3472](https://github.com/dryvist/ansible-proxmox-apps/issues/3472)) ([ae72fe6](https://github.com/dryvist/ansible-proxmox-apps/commit/ae72fe6fb0dedda8ad1ba4c1d85e6323123f28a3))

## [5.33.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.32.2...v5.33.0) (2026-11-09)


### Features

* **hatchet_docker:** assert the replica floor and derive ingress HA readiness ([#3474](https://github.com/dryvist/ansible-proxmox-apps/issues/3474)) ([234cb88](https://github.com/dryvist/ansible-proxmox-apps/commit/234cb887e8d1628e2721651c5e205b047e30a6d8))

## [5.32.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.32.1...v5.32.2) (2026-11-08)


### Bug Fixes

* **ntfy_docker:** reopen a recent closed ticket with state open ([#3467](https://github.com/dryvist/ansible-proxmox-apps/issues/3467)) ([92fa620](https://github.com/dryvist/ansible-proxmox-apps/commit/92fa62084651fef8384cabdbf9612de611878d71))

## [5.32.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.32.0...v5.32.1) (2026-11-08)


### Bug Fixes

* **media:** refuse to converge a stale media-stack checkout ([#3455](https://github.com/dryvist/ansible-proxmox-apps/issues/3455)) ([f265d07](https://github.com/dryvist/ansible-proxmox-apps/commit/f265d07a9f7177f3d08940bc87786c39ee1c8141))

## [5.32.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.31.0...v5.32.0) (2026-11-08)


### Features

* **agent_sandbox:** opt-in proxy path for default-bridge containers ([#3450](https://github.com/dryvist/ansible-proxmox-apps/issues/3450)) ([f8814fe](https://github.com/dryvist/ansible-proxmox-apps/commit/f8814fea52de8e802e90848956b4470acc132c11))
* **agent:** zcode run j-78ff022e6500a38e ([8cbcadb](https://github.com/dryvist/ansible-proxmox-apps/commit/8cbcadb6e871079741f5a752f531b1231fd0f29a))
* **cribl_stream:** drop proxy cache spans by prefix and new agent plumbing names ([#3451](https://github.com/dryvist/ansible-proxmox-apps/issues/3451)) ([72ec0b1](https://github.com/dryvist/ansible-proxmox-apps/commit/72ec0b1c7c450a913ba31afe86935865ae7b6860))
* **openhands:** install Agent Canvas through the package caches ([#3449](https://github.com/dryvist/ansible-proxmox-apps/issues/3449)) ([3d2b743](https://github.com/dryvist/ansible-proxmox-apps/commit/3d2b7434f408ff18eaf576f83ad55e5c01f421b4))
* **vikunja:** add the OpenHands trigger project, labels and bot ([#3447](https://github.com/dryvist/ansible-proxmox-apps/issues/3447)) ([f990491](https://github.com/dryvist/ansible-proxmox-apps/commit/f990491b4c1c19fa52d97176b2e52c9ffc59710e))

## [5.31.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.30.0...v5.31.0) (2026-11-08)


### Features

* **openhands:** add the role skeleton, inventory group and play ([#3443](https://github.com/dryvist/ansible-proxmox-apps/issues/3443)) ([72790b0](https://github.com/dryvist/ansible-proxmox-apps/commit/72790b0200145ecf63402532368f170feb42f90d))

## [5.30.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.29.2...v5.30.0) (2026-11-08)


### Features

* **vikunja:** allow webhooks to private addresses ([#3436](https://github.com/dryvist/ansible-proxmox-apps/issues/3436)) ([33fb1c5](https://github.com/dryvist/ansible-proxmox-apps/commit/33fb1c514663b8daea9695424a3fc3ff0bb3a9f6))

## [5.29.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.29.1...v5.29.2) (2026-11-08)


### Bug Fixes

* **deps:** pin ansible-secrets-management to v0.82.1 ([#3438](https://github.com/dryvist/ansible-proxmox-apps/issues/3438)) ([f1ddf00](https://github.com/dryvist/ansible-proxmox-apps/commit/f1ddf009955f302e1374c3898cf9c7aafc1a923d))

## [5.29.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.29.0...v5.29.1) (2026-11-08)


### Bug Fixes

* **grafana_stack:** deploy the critical Slack contact point ([#3435](https://github.com/dryvist/ansible-proxmox-apps/issues/3435)) ([cb0a7e3](https://github.com/dryvist/ansible-proxmox-apps/commit/cb0a7e3aa92afb04bfba47aa36e65f6c33b80600))
* **grafana_stack:** deploy the critical Slack contact point with the accelerator rule ([cb0a7e3](https://github.com/dryvist/ansible-proxmox-apps/commit/cb0a7e3aa92afb04bfba47aa36e65f6c33b80600))

## [5.29.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.28.1...v5.29.0) (2026-11-08)


### Features

* **wall:** pin MC8 router callers in the wall config ([#3416](https://github.com/dryvist/ansible-proxmox-apps/issues/3416)) ([0c69dfd](https://github.com/dryvist/ansible-proxmox-apps/commit/0c69dfd8dcc5bbd389d0250e4fdc4d2727b95076))


### Bug Fixes

* **cribl_stream:** drop router health-check spans before Phoenix ([#3414](https://github.com/dryvist/ansible-proxmox-apps/issues/3414)) ([d256ca5](https://github.com/dryvist/ansible-proxmox-apps/commit/d256ca5d431437baaec4ab502a67f5c3e9b36a35))
* **cribl_stream:** keep span metric labels and count agent runs ([#3422](https://github.com/dryvist/ansible-proxmox-apps/issues/3422)) ([17c7621](https://github.com/dryvist/ansible-proxmox-apps/commit/17c7621bbee50768d5d4d92ebc40721537092486))
* **renovate:** take first-party releases as soon as they exist ([#3421](https://github.com/dryvist/ansible-proxmox-apps/issues/3421)) ([e66a621](https://github.com/dryvist/ansible-proxmox-apps/commit/e66a621284f744eb50f1e9a0604ffa489679763a))

## [5.28.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.28.0...v5.28.1) (2026-11-07)


### Bug Fixes

* **media:** keep the media child log when its run times out ([#3412](https://github.com/dryvist/ansible-proxmox-apps/issues/3412)) ([a259141](https://github.com/dryvist/ansible-proxmox-apps/commit/a259141e7be0438e5951eec1388cbc6677ccc383))

## [5.28.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.27.0...v5.28.0) (2026-11-07)


### Features

* **caches:** add the PyPI, npm and raw download cache roles ([#3397](https://github.com/dryvist/ansible-proxmox-apps/issues/3397)) ([f89cc19](https://github.com/dryvist/ansible-proxmox-apps/commit/f89cc199e760ac72077a4a472c1fda8fb47dba53))
* **prometheus:** scrape media metrics ([#3402](https://github.com/dryvist/ansible-proxmox-apps/issues/3402)) ([05e254c](https://github.com/dryvist/ansible-proxmox-apps/commit/05e254c57d3aa3434f1d644a13223a3d4565f1a6))


### Bug Fixes

* **cribl_stream:** apply the plumbing span drop list to the Splunk trace leg ([#3403](https://github.com/dryvist/ansible-proxmox-apps/issues/3403)) ([065bfd8](https://github.com/dryvist/ansible-proxmox-apps/commit/065bfd8d527b56b38d2450312d476b0ea8ed8890))
* **prometheus:** name the model on the GPU engine scrape ([#3406](https://github.com/dryvist/ansible-proxmox-apps/issues/3406)) ([c5ec3f1](https://github.com/dryvist/ansible-proxmox-apps/commit/c5ec3f145208513d347aa2782652d0396b5905af))

## [5.27.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.26.2...v5.27.0) (2026-11-07)


### Features

* **object-storage:** add a private versioned logos bucket ([#3401](https://github.com/dryvist/ansible-proxmox-apps/issues/3401)) ([711ca96](https://github.com/dryvist/ansible-proxmox-apps/commit/711ca9648157b9239a52e793c85fabc7781c7309))

## [5.26.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.26.1...v5.26.2) (2026-11-07)


### Bug Fixes

* **postgres:** retry the PGDG key fetch ([#3398](https://github.com/dryvist/ansible-proxmox-apps/issues/3398)) ([1a4a6c7](https://github.com/dryvist/ansible-proxmox-apps/commit/1a4a6c7ae77b772ccf82eec8c4de4c6ca33b990a))

## [5.26.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.26.0...v5.26.1) (2026-11-07)


### Bug Fixes

* **cribl_stream:** make the Arize AX sink optional ([#3393](https://github.com/dryvist/ansible-proxmox-apps/issues/3393)) ([adefc1e](https://github.com/dryvist/ansible-proxmox-apps/commit/adefc1e305d8cb59bb7748ab3cc355318704060a))

## [5.26.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.25.0...v5.26.0) (2026-11-07)


### Features

* **cribl-stream:** keep declared metadata on local-agent OTLP logs ([#3387](https://github.com/dryvist/ansible-proxmox-apps/issues/3387)) ([2ebb757](https://github.com/dryvist/ansible-proxmox-apps/commit/2ebb75771c966c9954617d103d68e0a47504d20a))

## [5.25.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.24.1...v5.25.0) (2026-11-07)


### Features

* **grafana:** add an optional ClickHouse datasource ([#3383](https://github.com/dryvist/ansible-proxmox-apps/issues/3383)) ([c5d708e](https://github.com/dryvist/ansible-proxmox-apps/commit/c5d708eb8431cb90320a9302e21713449aef32b2))

## [5.24.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.24.0...v5.24.1) (2026-11-07)


### Bug Fixes

* **ci:** disable contract checkout credential persistence ([ef12844](https://github.com/dryvist/ansible-proxmox-apps/commit/ef1284483b76e3db6db801ae26fbeb61d005f631))
* **ci:** stop persisting checkout credentials in contract workflows ([#3379](https://github.com/dryvist/ansible-proxmox-apps/issues/3379)) ([ef12844](https://github.com/dryvist/ansible-proxmox-apps/commit/ef1284483b76e3db6db801ae26fbeb61d005f631))

## [5.24.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.23.0...v5.24.0) (2026-11-07)


### Features

* **wall:** rotate MC7, MC8 and MC9 after LEXICON ([#3374](https://github.com/dryvist/ansible-proxmox-apps/issues/3374)) ([6bc0d55](https://github.com/dryvist/ansible-proxmox-apps/commit/6bc0d55f62fb9ded4ee8088e6643467853b76803))

## [5.23.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.22.0...v5.23.0) (2026-11-07)


### Features

* **cribl_stream:** carry the five run tags through metrics, sinks and the AX projection ([#3361](https://github.com/dryvist/ansible-proxmox-apps/issues/3361)) ([7a0ef96](https://github.com/dryvist/ansible-proxmox-apps/commit/7a0ef966d54306aa733af1dc5aef2b10767646ce))


### Bug Fixes

* **cribl_stream:** accept agent accelerator in AX projection ([dce6cbe](https://github.com/dryvist/ansible-proxmox-apps/commit/dce6cbed90a0172ec1b0a0720ba4906c68c07841))
* **cribl_stream:** accept the agent accelerator value in the AX projection ([#3364](https://github.com/dryvist/ansible-proxmox-apps/issues/3364)) ([dce6cbe](https://github.com/dryvist/ansible-proxmox-apps/commit/dce6cbed90a0172ec1b0a0720ba4906c68c07841))
* **cribl_stream:** load run dimensions in bulk render fixture ([a34f025](https://github.com/dryvist/ansible-proxmox-apps/commit/a34f025a9a04e58af3002952a3209ca85ffd809e))
* **cribl_stream:** load run-tag defaults in the pipeline render test ([#3363](https://github.com/dryvist/ansible-proxmox-apps/issues/3363)) ([a34f025](https://github.com/dryvist/ansible-proxmox-apps/commit/a34f025a9a04e58af3002952a3209ca85ffd809e))

## [5.22.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.21.2...v5.22.0) (2026-11-07)


### Features

* **agent_sandbox:** export local job patches with opt-in publishing ([#3342](https://github.com/dryvist/ansible-proxmox-apps/issues/3342)) ([9787ef6](https://github.com/dryvist/ansible-proxmox-apps/commit/9787ef62bc63552c869398d7e34324a9ab9ac8f7))
* **agent-sandbox:** enable live CI resolver with tier inputs ([#3343](https://github.com/dryvist/ansible-proxmox-apps/issues/3343)) ([c32d483](https://github.com/dryvist/ansible-proxmox-apps/commit/c32d4836c76960444e7ffe9d09142e0512a5dfee))
* **cribl_stream:** fan out tagged agent telemetry ([#3354](https://github.com/dryvist/ansible-proxmox-apps/issues/3354)) ([da5056f](https://github.com/dryvist/ansible-proxmox-apps/commit/da5056fb123836c969041fbe76097e273aced17f))
* **cribl:** derive LLM span metrics from OTLP traces ([#3345](https://github.com/dryvist/ansible-proxmox-apps/issues/3345)) ([8c89cd2](https://github.com/dryvist/ansible-proxmox-apps/commit/8c89cd271417f2f67ba2730374dab29f95f64662))
* **cribl:** forward traces to the OpenTelemetry Collector behind a flag ([#3353](https://github.com/dryvist/ansible-proxmox-apps/issues/3353)) ([dfd20c8](https://github.com/dryvist/ansible-proxmox-apps/commit/dfd20c8fb76a25d8f28f0b9bd1f9e51597c6152f))
* **grafana:** install panel plugins from the object-storage mirror ([#3356](https://github.com/dryvist/ansible-proxmox-apps/issues/3356)) ([6cd4326](https://github.com/dryvist/ansible-proxmox-apps/commit/6cd4326cf3bd2dff5a4adb32f6337a6852cc4a3d))
* **grafana:** provision the LLM app plugin against the local router ([#3331](https://github.com/dryvist/ansible-proxmox-apps/issues/3331)) ([e1dbf74](https://github.com/dryvist/ansible-proxmox-apps/commit/e1dbf7463d1044559e261da75b0092e409995322))
* **hatchet:** add release-notes digest task to the gpu-fill worker ([#3324](https://github.com/dryvist/ansible-proxmox-apps/issues/3324)) ([2d6451c](https://github.com/dryvist/ansible-proxmox-apps/commit/2d6451c2f4d399183690db0d4e857130e5aa5c51))
* **hatchet:** schedule a bounded local eval with stored scores ([#3336](https://github.com/dryvist/ansible-proxmox-apps/issues/3336)) ([a281dd8](https://github.com/dryvist/ansible-proxmox-apps/commit/a281dd846d51d1ce17ae40949021c6adcf6fbc90))
* **prometheus:** add an optional direct histogram remote write ([#3348](https://github.com/dryvist/ansible-proxmox-apps/issues/3348)) ([57bbf33](https://github.com/dryvist/ansible-proxmox-apps/commit/57bbf3307d43b9ef18896fc1b51b05397339417f))
* **prometheus:** scrape LLM engines every 5 seconds ([#3344](https://github.com/dryvist/ansible-proxmox-apps/issues/3344)) ([a4ecedc](https://github.com/dryvist/ansible-proxmox-apps/commit/a4ecedca4a602061446e8e3824b81925a4105a1d))
* **wall:** add optional Grafana kiosk slides to the rotator ([#3346](https://github.com/dryvist/ansible-proxmox-apps/issues/3346)) ([7ece541](https://github.com/dryvist/ansible-proxmox-apps/commit/7ece5419fc7c3fce523355b45aed7b1c51d267f6))


### Bug Fixes

* **prometheus:** label accelerator scrapes by inventory ownership ([#3338](https://github.com/dryvist/ansible-proxmox-apps/issues/3338)) ([73f7ea8](https://github.com/dryvist/ansible-proxmox-apps/commit/73f7ea86b5c9cefc092dd35a44108e867ff25d76))

## [5.21.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.21.1...v5.21.2) (2026-11-06)


### Bug Fixes

* **cribl_stream:** map router trace names and caller tags for Langfuse ([#3337](https://github.com/dryvist/ansible-proxmox-apps/issues/3337)) ([a530c89](https://github.com/dryvist/ansible-proxmox-apps/commit/a530c89c37f18de527703fa095f5d0e8239949fd))

## [5.21.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.21.0...v5.21.1) (2026-11-06)


### Bug Fixes

* **hatchet:** disable the GPU fill workload on docker_ai ([#3320](https://github.com/dryvist/ansible-proxmox-apps/issues/3320)) ([6a11673](https://github.com/dryvist/ansible-proxmox-apps/commit/6a116736c936669afc073d8b812abb35ef13dbc1))

## [5.21.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.20.0...v5.21.0) (2026-11-05)


### Features

* **hatchet:** add a grounded Q&A fill workload with a cron top-up ([#3314](https://github.com/dryvist/ansible-proxmox-apps/issues/3314)) ([58e4886](https://github.com/dryvist/ansible-proxmox-apps/commit/58e4886303cbe24e85d42278d9065f5f4744de3f))
* **hatchet:** enable the GPU fill workload on the local chat routes ([#3315](https://github.com/dryvist/ansible-proxmox-apps/issues/3315)) ([8d29124](https://github.com/dryvist/ansible-proxmox-apps/commit/8d29124ed934c54fa9b29446d91ecb721e3e08dc))


### Bug Fixes

* **cribl_stream:** drop non-llm indexes on the llm HEC output ([#3316](https://github.com/dryvist/ansible-proxmox-apps/issues/3316)) ([7bfaf4b](https://github.com/dryvist/ansible-proxmox-apps/commit/7bfaf4b5c2169b0b51c209d35f74974f97489a3f))
* **cribl_stream:** render the llm index guard without the post-processing pipeline var ([#3317](https://github.com/dryvist/ansible-proxmox-apps/issues/3317)) ([b33d3a1](https://github.com/dryvist/ansible-proxmox-apps/commit/b33d3a1891cb814fdd0e4b93549d6c580ffa5fd6))

## [5.20.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.19.1...v5.20.0) (2026-11-05)


### Features

* **hatchet:** add router chat platform kind to the GPU fill worker ([#3309](https://github.com/dryvist/ansible-proxmox-apps/issues/3309)) ([140fa70](https://github.com/dryvist/ansible-proxmox-apps/commit/140fa70331524efc6ab0b0d8a6080516301b355e))


### Bug Fixes

* **homepage:** retire the source-build unit before compose deploys ([#3293](https://github.com/dryvist/ansible-proxmox-apps/issues/3293)) ([1f84363](https://github.com/dryvist/ansible-proxmox-apps/commit/1f843638978588a94e19654c486410b7027931d0))
* **prometheus-stack:** render blackbox job targets as lists ([#3307](https://github.com/dryvist/ansible-proxmox-apps/issues/3307)) ([075becc](https://github.com/dryvist/ansible-proxmox-apps/commit/075becc393ca582c6ba90db7bedc1d133d6bdb47))

## [5.19.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.19.0...v5.19.1) (2026-11-05)


### Bug Fixes

* **status-stack:** send a state value on Gatus OIDC authorize probes ([#3297](https://github.com/dryvist/ansible-proxmox-apps/issues/3297)) ([02a6bdd](https://github.com/dryvist/ansible-proxmox-apps/commit/02a6bdd1e451cfbe023f77587ea68366b384a712))

## [5.19.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.18.0...v5.19.0) (2026-11-05)


### Features

* **agent:** autonomous zcode run j-3b1cdae08d9a2849 ([#3290](https://github.com/dryvist/ansible-proxmox-apps/issues/3290)) ([3c216b5](https://github.com/dryvist/ansible-proxmox-apps/commit/3c216b56a3dd4ba4fefd74ab1f049507b11c4abc))
* **dashboards:** add the shared ui filter ([#3303](https://github.com/dryvist/ansible-proxmox-apps/issues/3303)) ([09e65f6](https://github.com/dryvist/ansible-proxmox-apps/commit/09e65f668eb0b9367529f82dd23393b20faa4691))
* **hatchet:** add node and promptfoo to the worker image ([#3299](https://github.com/dryvist/ansible-proxmox-apps/issues/3299)) ([c9a2d54](https://github.com/dryvist/ansible-proxmox-apps/commit/c9a2d54ace07107e6d19f04cf43d3312b6750cf9))


### Bug Fixes

* **github-runner:** age-clean the _diag slot directories ([#3292](https://github.com/dryvist/ansible-proxmox-apps/issues/3292)) ([3d024c9](https://github.com/dryvist/ansible-proxmox-apps/commit/3d024c9f4fc329af7d6cd90c0a8df7164d55c6fe))
* **grafana:** group alert notifications by alert name at the root ([#3287](https://github.com/dryvist/ansible-proxmox-apps/issues/3287)) ([dfbd30e](https://github.com/dryvist/ansible-proxmox-apps/commit/dfbd30e090f763bea77e5e39c99bb70267e4322f))
* **prometheus:** set 30s scrape timeout on node_exporter jobs ([#3294](https://github.com/dryvist/ansible-proxmox-apps/issues/3294)) ([747da7c](https://github.com/dryvist/ansible-proxmox-apps/commit/747da7c9c1a4c1557f0a48a88f76bdc18f883377))


### Performance

* **ci:** skip git collection reinstalls when the pinned ref is installed ([#3298](https://github.com/dryvist/ansible-proxmox-apps/issues/3298)) ([bdadec6](https://github.com/dryvist/ansible-proxmox-apps/commit/bdadec6566089214125f4ba3eeacdba5da4adf20))

## [5.18.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.17.0...v5.18.0) (2026-11-05)


### Features

* **youtrack:** reconcile Hub OAuth module and identity links ([#3288](https://github.com/dryvist/ansible-proxmox-apps/issues/3288)) ([8e596d3](https://github.com/dryvist/ansible-proxmox-apps/commit/8e596d356d9d4ee35b7cfc7c541a5305cafa9481))

## [5.17.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.16.0...v5.17.0) (2026-11-04)


### Features

* **agent_sandbox:** deny task-tracker hosts at the egress proxy ([#3256](https://github.com/dryvist/ansible-proxmox-apps/issues/3256)) ([434a1be](https://github.com/dryvist/ansible-proxmox-apps/commit/434a1bec9dd170fbd159a9277c79ec6d389d21ba))
* **agent:** autonomous zcode run j-ff1afbe83433455a ([#3251](https://github.com/dryvist/ansible-proxmox-apps/issues/3251)) ([d51da82](https://github.com/dryvist/ansible-proxmox-apps/commit/d51da827c9bcf56ebff65318957adb457808f962))
* **agent:** zcode run j-b1685a216df7db02 ([70fdac7](https://github.com/dryvist/ansible-proxmox-apps/commit/70fdac7572441d4229ee7b3c71b5bbb516ef95b4))
* **agent:** zcode run j-ff1afbe83433455a ([d51da82](https://github.com/dryvist/ansible-proxmox-apps/commit/d51da827c9bcf56ebff65318957adb457808f962))
* **grafana_stack:** deploy the accelerator alert rule from the pinned release ([#3213](https://github.com/dryvist/ansible-proxmox-apps/issues/3213)) ([a603a26](https://github.com/dryvist/ansible-proxmox-apps/commit/a603a2661c25b23ed78c8897690fe40936f6707c))
* **grafana_stack:** provide the critical Slack env vars ([#3261](https://github.com/dryvist/ansible-proxmox-apps/issues/3261)) ([c7f8ded](https://github.com/dryvist/ansible-proxmox-apps/commit/c7f8ded133ea2972525172f82d3455123c55d053))
* **ntfy:** post hermes-all to the status channel ([#3254](https://github.com/dryvist/ansible-proxmox-apps/issues/3254)) ([e45d479](https://github.com/dryvist/ansible-proxmox-apps/commit/e45d47920032fdeef5eafabcfb509b7373807b3e))
* **status_stack:** probe the production Dify and Langflow health endpoints ([#3205](https://github.com/dryvist/ansible-proxmox-apps/issues/3205)) ([0132cd1](https://github.com/dryvist/ansible-proxmox-apps/commit/0132cd138e5122dc8e5bde9463ffeca78b09d513))
* **vikunja:** enable Authelia OIDC alongside local login ([#3267](https://github.com/dryvist/ansible-proxmox-apps/issues/3267)) ([e04fdea](https://github.com/dryvist/ansible-proxmox-apps/commit/e04fdea077922b8b47fd264288cdd5ebb2e19808))
* **wall:** ClickHouse upstream and read-only auth include ([#3216](https://github.com/dryvist/ansible-proxmox-apps/issues/3216)) ([914cbb8](https://github.com/dryvist/ansible-proxmox-apps/commit/914cbb8b9e284c0437711588c4da1bb6a9579e62))
* **wall:** serve the LEXICON word-cloud feed from ClickHouse ([#3214](https://github.com/dryvist/ansible-proxmox-apps/issues/3214)) ([deb8772](https://github.com/dryvist/ansible-proxmox-apps/commit/deb87725f05417806853ad1e1e6d5eee1c6afa41))


### Bug Fixes

* **agent_sandbox:** load the deny list from role vars ([#3266](https://github.com/dryvist/ansible-proxmox-apps/issues/3266)) ([a313375](https://github.com/dryvist/ansible-proxmox-apps/commit/a3133753c212bde08477e57fcc93df41d595b440))
* **grafana_stack:** repeat non-critical alerts every 24h ([#3255](https://github.com/dryvist/ansible-proxmox-apps/issues/3255)) ([fb3f492](https://github.com/dryvist/ansible-proxmox-apps/commit/fb3f492745997be8dd9acdab4819891e4699c764))
* **hatchet_docker:** run the worker-token read in check mode ([#3258](https://github.com/dryvist/ansible-proxmox-apps/issues/3258)) ([3256fe3](https://github.com/dryvist/ansible-proxmox-apps/commit/3256fe35989d35fe7c419659e3b6157355bf3f0f))
* **leantime:** make storage/framework writable by the PHP-FPM user ([#3247](https://github.com/dryvist/ansible-proxmox-apps/issues/3247)) ([b9f538d](https://github.com/dryvist/ansible-proxmox-apps/commit/b9f538d9e13dc08677f1235853f8786d4e75a70e))
* **leantime:** make storage/framework writable by the PHP-FPM user ([#3248](https://github.com/dryvist/ansible-proxmox-apps/issues/3248)) ([70fdac7](https://github.com/dryvist/ansible-proxmox-apps/commit/70fdac7572441d4229ee7b3c71b5bbb516ef95b4))
* **monitor-targets:** skip guests published as stopped ([#3265](https://github.com/dryvist/ansible-proxmox-apps/issues/3265)) ([2c13208](https://github.com/dryvist/ansible-proxmox-apps/commit/2c13208a1e6ff99b8287473c77f01d11d9e471e0))
* **ntfy:** keep router-budget on the all-alerts Slack channel ([#3275](https://github.com/dryvist/ansible-proxmox-apps/issues/3275)) ([9d59f0d](https://github.com/dryvist/ansible-proxmox-apps/commit/9d59f0dfcb85f701377bc5d92fd18f16d9584543))
* **ntfy:** post report and noise topics only to their own channels ([#3249](https://github.com/dryvist/ansible-proxmox-apps/issues/3249)) ([6fad82a](https://github.com/dryvist/ansible-proxmox-apps/commit/6fad82a7105fbb0b046ebe5d2c8d0d9183685a08))
* **openbao:** fetch the grafana-alerts domain only when grafana_group is in the run ([#3281](https://github.com/dryvist/ansible-proxmox-apps/issues/3281)) ([b9379f8](https://github.com/dryvist/ansible-proxmox-apps/commit/b9379f81f387fa3a9eae4ac6cf66fe5ce04debc1))
* **pre-commit:** wait for the ansible-lint lock without busy-polling ([#3264](https://github.com/dryvist/ansible-proxmox-apps/issues/3264)) ([a4b1725](https://github.com/dryvist/ansible-proxmox-apps/commit/a4b17255d37255c0136a574ae3f39933acc4e80e))
* **vikunja:** ignore tier-owned projects in the visibility check ([#3278](https://github.com/dryvist/ansible-proxmox-apps/issues/3278)) ([4c09db6](https://github.com/dryvist/ansible-proxmox-apps/commit/4c09db69d53ae674b27b57a65d2a44f3e5ddd871))
* **vikunja:** pin the v2.7.1 release zip to its published digest ([#3268](https://github.com/dryvist/ansible-proxmox-apps/issues/3268)) ([c0e95eb](https://github.com/dryvist/ansible-proxmox-apps/commit/c0e95eb217e21c79e15c754791d93bf872fb2972))
* **vikunja:** run read-only uri calls in check mode ([#3273](https://github.com/dryvist/ansible-proxmox-apps/issues/3273)) ([7a0545d](https://github.com/dryvist/ansible-proxmox-apps/commit/7a0545d7a3ac5a8ae86b0b85d80f97362dec0ee9))
* **vikunja:** run the Hermes token probe and refuse a write that creates an object ([#3280](https://github.com/dryvist/ansible-proxmox-apps/issues/3280)) ([6be191a](https://github.com/dryvist/ansible-proxmox-apps/commit/6be191abc909c58c61c480bae07c4a01fb7a4a86))
* **vikunja:** skip projects the agent tier owns in the revoke loop ([#3270](https://github.com/dryvist/ansible-proxmox-apps/issues/3270)) ([2da6556](https://github.com/dryvist/ansible-proxmox-apps/commit/2da65563e40cee2ade0fa62d1791dc971ae3afb3))
* **vikunja:** skip tier-owned projects in the permission check ([#3279](https://github.com/dryvist/ansible-proxmox-apps/issues/3279)) ([d9673ef](https://github.com/dryvist/ansible-proxmox-apps/commit/d9673ef3643ca9548f4342d8b56d1ac4bf6a2a4d))
* **vikunja:** skip tier-owned projects when revoking app-agent shares ([2da6556](https://github.com/dryvist/ansible-proxmox-apps/commit/2da65563e40cee2ade0fa62d1791dc971ae3afb3))
* **wall:** render the ClickHouse auth include before the gateway config ([#3243](https://github.com/dryvist/ansible-proxmox-apps/issues/3243)) ([bdf9b39](https://github.com/dryvist/ansible-proxmox-apps/commit/bdf9b3991ecce062f9c925314010038d020739d0))

## [5.16.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.15.0...v5.16.0) (2026-11-03)


### Features

* disable OpenProject converge and skip oci-app containers ([#3201](https://github.com/dryvist/ansible-proxmox-apps/issues/3201)) ([2558165](https://github.com/dryvist/ansible-proxmox-apps/commit/2558165b5304365deeb5eb89625ae4d9bc232424))
* **hatchet-eval:** send eval LLM requests at low priority ([#3222](https://github.com/dryvist/ansible-proxmox-apps/issues/3222)) ([b0fdaf2](https://github.com/dryvist/ansible-proxmox-apps/commit/b0fdaf28f05e004a8013e08369e58497fd25eb78))
* **hatchet-eval:** tag fill-traffic eval requests for spend-log counting ([#3227](https://github.com/dryvist/ansible-proxmox-apps/issues/3227)) ([376d1fc](https://github.com/dryvist/ansible-proxmox-apps/commit/376d1fc41e79a415d70a83f1114410a9ca9741fb))
* **leantime:** add native Leantime role ([#3202](https://github.com/dryvist/ansible-proxmox-apps/issues/3202)) ([78534b6](https://github.com/dryvist/ansible-proxmox-apps/commit/78534b66ad162c94bf08a567feecc8b2f7cfa845))


### Bug Fixes

* **cribl_stream:** send only mlx:metrics events through the MLX pack to the LLM HEC output ([#3206](https://github.com/dryvist/ansible-proxmox-apps/issues/3206)) ([61e3333](https://github.com/dryvist/ansible-proxmox-apps/commit/61e33338e7dda2f85f9870ffd576e6124878eb7a))
* **e2e:** count Splunk query errors in the sentinel wait ([180978f](https://github.com/dryvist/ansible-proxmox-apps/commit/180978f077e571b22d25bd45ca85ee701e655db8))
* reword a changelog entry that names a guarded domain ([#3203](https://github.com/dryvist/ansible-proxmox-apps/issues/3203)) ([6cec0a6](https://github.com/dryvist/ansible-proxmox-apps/commit/6cec0a662df30dfc4e4c4c3d0297c6d95f47f432))
* **status_stack:** give autokuma its own tag and tag status tasks by component ([#3190](https://github.com/dryvist/ansible-proxmox-apps/issues/3190)) ([4475201](https://github.com/dryvist/ansible-proxmox-apps/commit/447520124003abc8b833ce24725eb5648f4dbc9c))

## [5.15.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.14.0...v5.15.0) (2026-11-02)


### Features

* **agent_sandbox:** authorize second operator workstation dispatch and allowlist keys ([#3135](https://github.com/dryvist/ansible-proxmox-apps/issues/3135)) ([431e6ee](https://github.com/dryvist/ansible-proxmox-apps/commit/431e6ee07f3a5b5f503c9eb77f239993637201c7))
* **agent_sandbox:** pin nix-agent-sandbox v1.9.0 ([#3143](https://github.com/dryvist/ansible-proxmox-apps/issues/3143)) ([03785c2](https://github.com/dryvist/ansible-proxmox-apps/commit/03785c282ed6108214db4ac81502ed83fea10c29))
* **agents:** record the hatchet_docker container-runtime exception ([#3139](https://github.com/dryvist/ansible-proxmox-apps/issues/3139)) ([98fefbb](https://github.com/dryvist/ansible-proxmox-apps/commit/98fefbb4a2c0432ef12f0a4d178b9f68604b1790))
* **app-agents:** provision Vikunja read and Zammad write identities ([#3158](https://github.com/dryvist/ansible-proxmox-apps/issues/3158)) ([75a3637](https://github.com/dryvist/ansible-proxmox-apps/commit/75a363713bc64a895f81ce79c083b9c5e1796756))
* **cribl_stream:** add entry tags so each part converges alone ([#3174](https://github.com/dryvist/ansible-proxmox-apps/issues/3174)) ([7e87a94](https://github.com/dryvist/ansible-proxmox-apps/commit/7e87a943c1069552a98977ccc3a7f5cf04084f08))
* **cribl_stream:** bucket Langfuse trace ids by clock hour ([#3170](https://github.com/dryvist/ansible-proxmox-apps/issues/3170)) ([255d6a7](https://github.com/dryvist/ansible-proxmox-apps/commit/255d6a71d24949576cdd661b6ba2db4cc4de4739))
* **hatchet_docker:** add an opt-in GPU-fill worker with per-role concurrency ([#3140](https://github.com/dryvist/ansible-proxmox-apps/issues/3140)) ([662a87e](https://github.com/dryvist/ansible-proxmox-apps/commit/662a87e8061006b22f574f6c7e44656775d3bdce))
* **hatchet_docker:** enable the GPU fill worker with a no-op platform ([#3164](https://github.com/dryvist/ansible-proxmox-apps/issues/3164)) ([ce1a5ed](https://github.com/dryvist/ansible-proxmox-apps/commit/ce1a5ed5b8a78290df56a95585cbb46e2d4be334))
* **hatchet_docker:** gate GPU-fill dispatch on interactive latency ([#3147](https://github.com/dryvist/ansible-proxmox-apps/issues/3147)) ([8047d11](https://github.com/dryvist/ansible-proxmox-apps/commit/8047d116c4c00722ad4b720857894c80a2571b9a))
* **hatchet_docker:** run scheduled role evals from the Hatchet worker ([#3149](https://github.com/dryvist/ansible-proxmox-apps/issues/3149)) ([0d9e430](https://github.com/dryvist/ansible-proxmox-apps/commit/0d9e4305c1e4254a3341a811e5ee614bd9b8cbba))
* **hatchet_docker:** run split Hatchet v0.114.2 services on the docker-ai pair ([#3144](https://github.com/dryvist/ansible-proxmox-apps/issues/3144)) ([524f2e1](https://github.com/dryvist/ansible-proxmox-apps/commit/524f2e134047ed6fc7f1f1fbe9cbc7ba69a87502))
* **hatchet:** kill test A playbook and its OpenBao domain guard ([#3166](https://github.com/dryvist/ansible-proxmox-apps/issues/3166)) ([cce8392](https://github.com/dryvist/ansible-proxmox-apps/commit/cce83927f758b0b5b0f11972bbe43788630a521b))
* **monitoring:** add a Home Assistant HTTP health target ([#3122](https://github.com/dryvist/ansible-proxmox-apps/issues/3122)) ([735abc2](https://github.com/dryvist/ansible-proxmox-apps/commit/735abc2d216144f211c93409150157b31037418d))
* **object_storage:** add the versioned system1 bucket ([#3136](https://github.com/dryvist/ansible-proxmox-apps/issues/3136)) ([9a01544](https://github.com/dryvist/ansible-proxmox-apps/commit/9a015448875f597b7b33cbe29b976778d8fb4486))
* **prometheus:** scrape the SGLang GPU engine in the llm_gpu_engine job ([#3159](https://github.com/dryvist/ansible-proxmox-apps/issues/3159)) ([9a341c8](https://github.com/dryvist/ansible-proxmox-apps/commit/9a341c871c6c8d1a4a56275e64fe05e4954f7da2))
* **status_stack:** probe specialist-eval guests over HTTP from Gatus ([#3172](https://github.com/dryvist/ansible-proxmox-apps/issues/3172)) ([36ae2d4](https://github.com/dryvist/ansible-proxmox-apps/commit/36ae2d4729bec19a5458125c6d4ad2ea3bd7d749))
* **traefik:** add one-run dashboard password resync from OpenBao ([#3131](https://github.com/dryvist/ansible-proxmox-apps/issues/3131)) ([ffaedba](https://github.com/dryvist/ansible-proxmox-apps/commit/ffaedba457a02afd40729b8ce4e4c91c117efc2d))


### Bug Fixes

* **agent_sandbox:** pin nix-agent-sandbox ab4f346 and its job image ([#3132](https://github.com/dryvist/ansible-proxmox-apps/issues/3132)) ([0b1bfc3](https://github.com/dryvist/ansible-proxmox-apps/commit/0b1bfc3d1f7d933f3bb2cade291c2ea6667228a5))
* **agent_sandbox:** pin nix-agent-sandbox v1.10.0 and source the dispatcher result helper ([#3157](https://github.com/dryvist/ansible-proxmox-apps/issues/3157)) ([1b546d9](https://github.com/dryvist/ansible-proxmox-apps/commit/1b546d9225299a2fe106a5c1baf8c5110be4eca1))
* **agent_sandbox:** pin nix-agent-sandbox v1.10.2 and its job image ([#3165](https://github.com/dryvist/ansible-proxmox-apps/issues/3165)) ([1a201a8](https://github.com/dryvist/ansible-proxmox-apps/commit/1a201a87fcb3aefc3f5e641fab83991ce2b7188a))
* **agent_sandbox:** pin nix-agent-sandbox v1.10.3 ([#3167](https://github.com/dryvist/ansible-proxmox-apps/issues/3167)) ([c8a736e](https://github.com/dryvist/ansible-proxmox-apps/commit/c8a736ef8554904b38604dbd12fe208864df9450))
* **agent_sandbox:** pin nix-agent-sandbox v1.10.4 and its job image ([#3169](https://github.com/dryvist/ansible-proxmox-apps/issues/3169)) ([3142ab4](https://github.com/dryvist/ansible-proxmox-apps/commit/3142ab4f97e6a31cea7ad18392568aecd80cf0d0))
* **agent_sandbox:** pull the ZCode Web image before compose and clear interrupted recreates ([#3133](https://github.com/dryvist/ansible-proxmox-apps/issues/3133)) ([734ba22](https://github.com/dryvist/ansible-proxmox-apps/commit/734ba225537526cca235e6f2b0276641d8499f54))
* **agent_sandbox:** run the dispatcher with its own HOME ([#3154](https://github.com/dryvist/ansible-proxmox-apps/issues/3154)) ([ee9536c](https://github.com/dryvist/ansible-proxmox-apps/commit/ee9536cfe732b1dbd0169dea2d5232c7d5decde5))
* **app-agents:** reconcile exact per-tier identities and rights ([#3161](https://github.com/dryvist/ansible-proxmox-apps/issues/3161)) ([b0a4a51](https://github.com/dryvist/ansible-proxmox-apps/commit/b0a4a51aacae217d91b2c992f95b7613d2fdafb8))
* **ci:** scope workflow permissions per job ([#3121](https://github.com/dryvist/ansible-proxmox-apps/issues/3121)) ([181eb36](https://github.com/dryvist/ansible-proxmox-apps/commit/181eb36f19f1e7fa88e4e616dbea0a62fe6c6dab))
* **cribl_stream:** drop coding-agent file-read and snapshot spans ([#3153](https://github.com/dryvist/ansible-proxmox-apps/issues/3153)) ([d0e1f50](https://github.com/dryvist/ansible-proxmox-apps/commit/d0e1f50d72ca043d14d3206aacf789d4d86eb9a3))
* **cribl_stream:** drop coding-agent response-stream spans ([#3163](https://github.com/dryvist/ansible-proxmox-apps/issues/3163)) ([2c0c4d4](https://github.com/dryvist/ansible-proxmox-apps/commit/2c0c4d4e478bc530b19fc494f3fb6bf294cee8a3))
* **cribl_stream:** drop nine more coding-agent plumbing span names ([#3168](https://github.com/dryvist/ansible-proxmox-apps/issues/3168)) ([117f9d1](https://github.com/dryvist/ansible-proxmox-apps/commit/117f9d17c03b4b403d787701619e34e6223ec2e9))
* **cribl_stream:** read the trace id and start time Cribl spans carry ([#3171](https://github.com/dryvist/ansible-proxmox-apps/issues/3171)) ([d0c4191](https://github.com/dryvist/ansible-proxmox-apps/commit/d0c41910f5b196b17e948717cd70896aa2668de1))
* **cribl:** route Prometheus samples through indexed pipeline ([#3199](https://github.com/dryvist/ansible-proxmox-apps/issues/3199)) ([c9ac169](https://github.com/dryvist/ansible-proxmox-apps/commit/c9ac1695a99ad9e975e3f88b712d11375c894f83))
* **deps:** bump ansible-secrets-management v0.60.2 -&gt; v0.60.3 ([#3197](https://github.com/dryvist/ansible-proxmox-apps/issues/3197)) ([fe41f3a](https://github.com/dryvist/ansible-proxmox-apps/commit/fe41f3a5d9670149c4e9d82db84a7d4a63d9deab))
* **deps:** bump Gatus to v5.38.0 ([#3188](https://github.com/dryvist/ansible-proxmox-apps/issues/3188)) ([6530754](https://github.com/dryvist/ansible-proxmox-apps/commit/65307543ce557d7f3949d5ec0c60fa4bfc1d2621))
* **deps:** bump Healthchecks to v5.0.2 ([#3183](https://github.com/dryvist/ansible-proxmox-apps/issues/3183)) ([de6e594](https://github.com/dryvist/ansible-proxmox-apps/commit/de6e5948b0c63d31a7c86926d0320b6a5aeb8a41))
* **deps:** bump Home Assistant to 2026.10.4 ([#3184](https://github.com/dryvist/ansible-proxmox-apps/issues/3184)) ([c1cca47](https://github.com/dryvist/ansible-proxmox-apps/commit/c1cca47da661a95f79ae19ae4e23bc974ac87fea))
* **deps:** bump homelab-contracts to v5.45.0 ([#3186](https://github.com/dryvist/ansible-proxmox-apps/issues/3186)) ([c078ffd](https://github.com/dryvist/ansible-proxmox-apps/commit/c078ffd292063ae2b16da08a392f259cab86e546))
* **deps:** bump n8n to 2.45.4 ([#3185](https://github.com/dryvist/ansible-proxmox-apps/issues/3185)) ([e1b7a2d](https://github.com/dryvist/ansible-proxmox-apps/commit/e1b7a2dfa411c599e275792aaccc7c8945e9ccd2))
* **deps:** bump nix-agent-sandbox v1.10.5 -&gt; v1.10.6 ([#3178](https://github.com/dryvist/ansible-proxmox-apps/issues/3178)) ([4b23184](https://github.com/dryvist/ansible-proxmox-apps/commit/4b23184336f06a044d09fd064d2cf7db2bc23f6b))
* **deps:** bump nix-agent-sandbox v1.10.6 -&gt; v1.11.1 ([#3191](https://github.com/dryvist/ansible-proxmox-apps/issues/3191)) ([0be6947](https://github.com/dryvist/ansible-proxmox-apps/commit/0be6947b76c203bd4018be3c7941c0971558188d))
* **deps:** bump nix-agent-sandbox v1.11.1 -&gt; v1.11.3 ([#3198](https://github.com/dryvist/ansible-proxmox-apps/issues/3198)) ([678313d](https://github.com/dryvist/ansible-proxmox-apps/commit/678313dfba7ba6590ea13e3e15110a8f3c012cfe))
* **deps:** bump OpenBao client to 2.7.2 ([#3181](https://github.com/dryvist/ansible-proxmox-apps/issues/3181)) ([55ae7fd](https://github.com/dryvist/ansible-proxmox-apps/commit/55ae7fd175b58fabb8cf0c63b244ba4d8d7ce741))
* **deps:** bump RustFS to 1.0.4 ([#3180](https://github.com/dryvist/ansible-proxmox-apps/issues/3180)) ([d85bb33](https://github.com/dryvist/ansible-proxmox-apps/commit/d85bb338c5f254b29e0b1c8fdd94db8965a1e759))
* **deps:** bump VictoriaMetrics to 1.155.0 ([#3182](https://github.com/dryvist/ansible-proxmox-apps/issues/3182)) ([e5f1f47](https://github.com/dryvist/ansible-proxmox-apps/commit/e5f1f47f48cc060ea76d4d1a51becf82212e8174))
* **deps:** pin dryvist.secrets_management to main at the v0.60.0 promotion ([#3179](https://github.com/dryvist/ansible-proxmox-apps/issues/3179)) ([459bb89](https://github.com/dryvist/ansible-proxmox-apps/commit/459bb899fb65eed4cf182ab86dfae92aa477cb50))
* **deps:** pin dryvist.secrets_management to v0.60.2 ([#3193](https://github.com/dryvist/ansible-proxmox-apps/issues/3193)) ([664ef7a](https://github.com/dryvist/ansible-proxmox-apps/commit/664ef7a2aad1c13260c283d03a8dda02656953fc))
* **deps:** update grafana-dashboards to v1.12.0 ([#3194](https://github.com/dryvist/ansible-proxmox-apps/issues/3194)) ([65e882f](https://github.com/dryvist/ansible-proxmox-apps/commit/65e882f3eb9c699648218efb1345eab426853a50))
* **docker_engine:** fail fast when a Docker LXC lacks keyctl or fuse ([#3138](https://github.com/dryvist/ansible-proxmox-apps/issues/3138)) ([67c4571](https://github.com/dryvist/ansible-proxmox-apps/commit/67c4571ca927841df6765d4306d30c8d8f3a5d69))
* **docker_engine:** render the Docker apt repository line on one line ([#3196](https://github.com/dryvist/ansible-proxmox-apps/issues/3196)) ([270ba66](https://github.com/dryvist/ansible-proxmox-apps/commit/270ba663db1b89e6d3a9d0f7c01b0a908a8fb265))
* **grafana_stack:** converge the stack and its provisioning as separate tagged parts ([#3192](https://github.com/dryvist/ansible-proxmox-apps/issues/3192)) ([9d5ba61](https://github.com/dryvist/ansible-proxmox-apps/commit/9d5ba61d47355aa203f6c0a95fd79e8bf4ffea4f))
* **hatchet_docker:** bind to the apps primary and remove orphans ([#3146](https://github.com/dryvist/ansible-proxmox-apps/issues/3146)) ([1095555](https://github.com/dryvist/ansible-proxmox-apps/commit/1095555f5d0c79995341c87020ffff470d40724c))
* **hatchet_docker:** pass container env ports as strings ([#3148](https://github.com/dryvist/ansible-proxmox-apps/issues/3148)) ([0a7076f](https://github.com/dryvist/ansible-proxmox-apps/commit/0a7076f997884e96369f5f7ea7c7a052bca6b7cb))
* **hatchet_docker:** read one-shot container output before removal ([#3150](https://github.com/dryvist/ansible-proxmox-apps/issues/3150)) ([7f2572e](https://github.com/dryvist/ansible-proxmox-apps/commit/7f2572e11d1b17b1498c25e3497cd5fcc1230ae3))
* **hatchet_docker:** report one-shot exit code and masked output tail ([#3151](https://github.com/dryvist/ansible-proxmox-apps/issues/3151)) ([5940971](https://github.com/dryvist/ansible-proxmox-apps/commit/5940971b0da6e6a4df25f9db97af21e103ce443d))
* **hatchet:** publish the worker token with its own unlock token and read it from its leaf ([#3173](https://github.com/dryvist/ansible-proxmox-apps/issues/3173)) ([8f0a375](https://github.com/dryvist/ansible-proxmox-apps/commit/8f0a375f899e32dee052a0dabc8953e88a77baac))
* **hatchet:** render the cookie secret as an auth key and an encryption key ([#3162](https://github.com/dryvist/ansible-proxmox-apps/issues/3162)) ([dba6e30](https://github.com/dryvist/ansible-proxmox-apps/commit/dba6e303d67e91e7ed68b362508e7665866559ab))
* **hatchet:** report the masked engine log tail when the compose deploy fails ([#3156](https://github.com/dryvist/ansible-proxmox-apps/issues/3156)) ([4c96389](https://github.com/dryvist/ansible-proxmox-apps/commit/4c963891b959540b2cacb5f7c069ed94f5d4299f))
* **inventory:** put the selected vLLM engine guest in llm_vllm_group ([#3126](https://github.com/dryvist/ansible-proxmox-apps/issues/3126)) ([ad64817](https://github.com/dryvist/ansible-proxmox-apps/commit/ad64817c1cf4cd9ed0d165eaa85bd9ed9e5c58cf))
* **inventory:** scrape the selected vLLM engine through llm_gpu_engine_group ([#3127](https://github.com/dryvist/ansible-proxmox-apps/issues/3127)) ([02af6a1](https://github.com/dryvist/ansible-proxmox-apps/commit/02af6a1841944d01c8217f000d4be64b1bd55538))
* **object_storage:** restart RustFS when its binary changes ([#3189](https://github.com/dryvist/ansible-proxmox-apps/issues/3189)) ([9388931](https://github.com/dryvist/ansible-proxmox-apps/commit/9388931e5441ee0c31e3e1993d7684e4ff82cb10))
* **postgres:** let the standby delay replay for long queries ([#3130](https://github.com/dryvist/ansible-proxmox-apps/issues/3130)) ([7a6b54b](https://github.com/dryvist/ansible-proxmox-apps/commit/7a6b54be43ad02c5126ab32ab734c2e4d0614258))
* **site:** configure the apt proxy on scoped hatchet_docker converges ([#3137](https://github.com/dryvist/ansible-proxmox-apps/issues/3137)) ([c7c9626](https://github.com/dryvist/ansible-proxmox-apps/commit/c7c96261028e808685540781b89a7a5ef034aaa6))
* **technitium_dns:** read FWD rData with the API camelCase keys ([#3141](https://github.com/dryvist/ansible-proxmox-apps/issues/3141)) ([6ba0fb4](https://github.com/dryvist/ansible-proxmox-apps/commit/6ba0fb4cf0651dcf22237dc20e5e3e4eb9cc8503))
* **technitium_dns:** read FWD rData with the API's camelCase keys ([6ba0fb4](https://github.com/dryvist/ansible-proxmox-apps/commit/6ba0fb4cf0651dcf22237dc20e5e3e4eb9cc8503))
* **traefik:** honor failover health ports ([#3128](https://github.com/dryvist/ansible-proxmox-apps/issues/3128)) ([673673f](https://github.com/dryvist/ansible-proxmox-apps/commit/673673f2ac02acf8a70b5e4a01914c6a25825b1e))
* **validate:** check SSH host-key coverage in the live pipeline validation ([#3123](https://github.com/dryvist/ansible-proxmox-apps/issues/3123)) ([c9c4900](https://github.com/dryvist/ansible-proxmox-apps/commit/c9c49005dc19b14f2cd5e55d5825729b09a6e6d6))

## [5.14.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.13.0...v5.14.0) (2026-10-31)


### Features

* **upgrade:** group LXC guests into upgrade waves and batch by 14 ([#3118](https://github.com/dryvist/ansible-proxmox-apps/issues/3118)) ([bc8134f](https://github.com/dryvist/ansible-proxmox-apps/commit/bc8134fa3ed2b278d45d02e1ee0f53f267fd726b))


### Bug Fixes

* **postgres:** start the ai-cluster pg_dump timers inside the maintenance window ([#3117](https://github.com/dryvist/ansible-proxmox-apps/issues/3117)) ([1eb40ac](https://github.com/dryvist/ansible-proxmox-apps/commit/1eb40acf00141cabe446d317e8bca8daf8b9d6a2))

## [5.13.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.12.6...v5.13.0) (2026-10-30)


### Features

* **cribl_stream:** enable the Mac Edge fan-out pack connections by default ([#3112](https://github.com/dryvist/ansible-proxmox-apps/issues/3112)) ([0085e05](https://github.com/dryvist/ansible-proxmox-apps/commit/0085e055a4c21f9c1ccc3675b594144574f94cff))

## [5.12.6](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.12.5...v5.12.6) (2026-10-30)


### Bug Fixes

* align Hindsight monitoring with shared desired state ([b90446f](https://github.com/dryvist/ansible-proxmox-apps/commit/b90446f9eefa9ca058cbbfa909febe5e5a24856c))
* **glance:** pin the published v0.8.7 release checksum ([#3103](https://github.com/dryvist/ansible-proxmox-apps/issues/3103)) ([1823ea0](https://github.com/dryvist/ansible-proxmox-apps/commit/1823ea019ee215c8fb8b08b18c70a4acdef69bc2))

## [5.12.5](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.12.4...v5.12.5) (2026-10-30)


### Bug Fixes

* **glance:** pin the published v0.8.7 release checksum ([#3102](https://github.com/dryvist/ansible-proxmox-apps/issues/3102)) ([fc9f72e](https://github.com/dryvist/ansible-proxmox-apps/commit/fc9f72efffd20e7dd55bd0341287fc66098e6c52))

## [5.12.4](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.12.3...v5.12.4) (2026-10-30)


### Bug Fixes

* **github_runner:** give job environments the configured OpenBao address ([#3095](https://github.com/dryvist/ansible-proxmox-apps/issues/3095)) ([a01aa35](https://github.com/dryvist/ansible-proxmox-apps/commit/a01aa359e9bcdf2a3d8447b3f6597da5bc7ea7e8))
* **ntfy_docker:** skip search matches that have no ticket id ([#3093](https://github.com/dryvist/ansible-proxmox-apps/issues/3093)) ([0f3fb16](https://github.com/dryvist/ansible-proxmox-apps/commit/0f3fb1625bb54ab73f200a922ca5a187f5b8f1cf))

## [5.12.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.12.2...v5.12.3) (2026-10-30)


### Bug Fixes

* **apt_cacher_ng:** allow pytorch.org HTTPS tunnels ([#3089](https://github.com/dryvist/ansible-proxmox-apps/issues/3089)) ([3d1d93c](https://github.com/dryvist/ansible-proxmox-apps/commit/3d1d93c915425bf78b28e83893d159f0bc2dadcd))
* **ntfy_docker:** key alert tickets on the alert name and reopen recent ones ([#3091](https://github.com/dryvist/ansible-proxmox-apps/issues/3091)) ([811317c](https://github.com/dryvist/ansible-proxmox-apps/commit/811317c2bdb30560753061cc6d6332ee2985a6c9))
* **pbs_group:** read PBS task logs from two-character directories only ([#3086](https://github.com/dryvist/ansible-proxmox-apps/issues/3086)) ([77bac5e](https://github.com/dryvist/ansible-proxmox-apps/commit/77bac5e6d4d7dc5fc9a514e3380410caed7f0a13))

## [5.12.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.12.1...v5.12.2) (2026-10-30)


### Bug Fixes

* **cribl:** scan only the owned pack orgs by default ([#3080](https://github.com/dryvist/ansible-proxmox-apps/issues/3080)) ([1ed5c01](https://github.com/dryvist/ansible-proxmox-apps/commit/1ed5c016afbccfceec699b778b3242151609307e))
* **homeassistant:** trust the Traefik ingress as a reverse proxy ([#3081](https://github.com/dryvist/ansible-proxmox-apps/issues/3081)) ([d4e3d3d](https://github.com/dryvist/ansible-proxmox-apps/commit/d4e3d3d21939abc181a27b6eb96fa6d5001eb301))
* **proxmox_backup_server:** log why a status row found no task ([#3079](https://github.com/dryvist/ansible-proxmox-apps/issues/3079)) ([7d600bf](https://github.com/dryvist/ansible-proxmox-apps/commit/7d600bfac81cd12dd16d788b89626513b7d371ea))
* **proxmox_backup_server:** match the prune task by datastore name ([#3085](https://github.com/dryvist/ansible-proxmox-apps/issues/3085)) ([e6b0a0f](https://github.com/dryvist/ansible-proxmox-apps/commit/e6b0a0f021ffb4a2dd6c1404b82579377a5cd950))

## [5.12.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.12.0...v5.12.1) (2026-10-30)


### Bug Fixes

* **cribl_packs:** mirror the packs published under the JacobPEvans org ([#3074](https://github.com/dryvist/ansible-proxmox-apps/issues/3074)) ([1f15a57](https://github.com/dryvist/ansible-proxmox-apps/commit/1f15a5735a72e78de395a5fe2b2283374a7941f8))
* **cribl_stream:** gate the Mac Edge fan-out pack connections behind a flag ([#3075](https://github.com/dryvist/ansible-proxmox-apps/issues/3075)) ([b714851](https://github.com/dryvist/ansible-proxmox-apps/commit/b7148516dc6374ed496197becf1c56a65d21de1c))
* **pbs:** give the status timer delay in seconds ([#3059](https://github.com/dryvist/ansible-proxmox-apps/issues/3059)) ([e5df6c4](https://github.com/dryvist/ansible-proxmox-apps/commit/e5df6c4009a2bc9683f937eb6cdd771520c7ca84))

## [5.12.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.11.0...v5.12.0) (2026-10-30)


### Features

* **ansible-proxmox-apps:** use shared Ansible runner ([#3052](https://github.com/dryvist/ansible-proxmox-apps/issues/3052)) ([4643fbc](https://github.com/dryvist/ansible-proxmox-apps/commit/4643fbcd5f907f8de1aedefb8fc42828c81db7e3))
* route Mac Edge events through the macOS fan-out pack ([#3051](https://github.com/dryvist/ansible-proxmox-apps/issues/3051)) ([bcc464f](https://github.com/dryvist/ansible-proxmox-apps/commit/bcc464f46fe29d13a7601a1d59a047390581f652))


### Bug Fixes

* **cribl_stream:** drop raw session files from Splunk ([#3069](https://github.com/dryvist/ansible-proxmox-apps/issues/3069)) ([5da4580](https://github.com/dryvist/ansible-proxmox-apps/commit/5da45800187bb5d491a9ea0c99006074c44677ec))
* **haproxy:** turn off the UDP stream access log ([#3053](https://github.com/dryvist/ansible-proxmox-apps/issues/3053)) ([4fb07ef](https://github.com/dryvist/ansible-proxmox-apps/commit/4fb07ef24b9fb91594d16665d9a5cdbf637eb276))
* **homarr:** default key lookup before first ([#3063](https://github.com/dryvist/ansible-proxmox-apps/issues/3063)) ([67ccc39](https://github.com/dryvist/ansible-proxmox-apps/commit/67ccc3907e1df70a68ee5f31ec6d295a6f4caccd))
* **homarr:** read the existing key from the pre-install snapshot only ([#3071](https://github.com/dryvist/ansible-proxmox-apps/issues/3071)) ([d2529da](https://github.com/dryvist/ansible-proxmox-apps/commit/d2529da4ac18df8741b6d12f16362a62ac26533c))
* **proxmox_backup_server:** drop the enterprise source before the first apt refresh ([#3057](https://github.com/dryvist/ansible-proxmox-apps/issues/3057)) ([daf80ac](https://github.com/dryvist/ansible-proxmox-apps/commit/daf80ac2665b03b90514154d442dd18b771d1202))
* **proxmox_backup_server:** own the runtime directory as the service user before the services start ([#3066](https://github.com/dryvist/ansible-proxmox-apps/issues/3066)) ([e4625d3](https://github.com/dryvist/ansible-proxmox-apps/commit/e4625d3a56cd8e3c7fbeff9f961c91c41c44781c))
* **proxmox_backup_server:** refresh apt with --error-on=any after each source change ([#3060](https://github.com/dryvist/ansible-proxmox-apps/issues/3060)) ([d6f038f](https://github.com/dryvist/ansible-proxmox-apps/commit/d6f038fe0b1b382313da1d61a8b22e3a8d226871))
* **proxmox_backup_server:** remove enterprise repository sources by vendor host ([#3062](https://github.com/dryvist/ansible-proxmox-apps/issues/3062)) ([36af72a](https://github.com/dryvist/ansible-proxmox-apps/commit/36af72a18751052f5cbc71badf768e5eb0756372))
* **proxmox_backup_server:** report runtime directory and unit identity when the services fail to start ([#3064](https://github.com/dryvist/ansible-proxmox-apps/issues/3064)) ([4517494](https://github.com/dryvist/ansible-proxmox-apps/commit/4517494cb2a75ebbab2b71d8b7ed236512e393b5))
* **schedules:** move scheduled jobs off the grid ([#3058](https://github.com/dryvist/ansible-proxmox-apps/issues/3058)) ([b5c2f6c](https://github.com/dryvist/ansible-proxmox-apps/commit/b5c2f6c05c5caea8a25002be3e0c89f731127031))
* **secrets:** drop the expected writer policy assertion from seed_generated callers ([#3067](https://github.com/dryvist/ansible-proxmox-apps/issues/3067)) ([0cdf1e2](https://github.com/dryvist/ansible-proxmox-apps/commit/0cdf1e27cbbeee2d1cab60300c1b1dd8c7613bb4))

## [5.11.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.10.0...v5.11.0) (2026-10-28)


### Features

* **grafana_stack:** deploy grafana-dashboards v1.11.0 ([#3046](https://github.com/dryvist/ansible-proxmox-apps/issues/3046)) ([9fac067](https://github.com/dryvist/ansible-proxmox-apps/commit/9fac0674d961af13ad0ef16877c60d9c9d821cf6))
* **homebox:** add the Nautobot to Homebox feed playbook ([#3021](https://github.com/dryvist/ansible-proxmox-apps/issues/3021)) ([25d9f21](https://github.com/dryvist/ansible-proxmox-apps/commit/25d9f215536aa62adc1159b4a83d4dbf0d8c6245))
* **homebox:** mint and publish a service API key ([#3032](https://github.com/dryvist/ansible-proxmox-apps/issues/3032)) ([c7103c4](https://github.com/dryvist/ansible-proxmox-apps/commit/c7103c405849012a8e7bee955cd385f774358be1))
* **inventory:** let group_vars name the guest map that owns an ambiguous key ([#3043](https://github.com/dryvist/ansible-proxmox-apps/issues/3043)) ([aceb872](https://github.com/dryvist/ansible-proxmox-apps/commit/aceb872a602043cee8a22d30c35e798e8f7521bb))
* **nautobot:** add the workstation one-off that publishes the pipeline and sync-write tokens ([#3039](https://github.com/dryvist/ansible-proxmox-apps/issues/3039)) ([c99418d](https://github.com/dryvist/ansible-proxmox-apps/commit/c99418d3533995b5b99c8df13eac42b18adf29fd))
* **nautobot:** back up the database offsite every night ([#3022](https://github.com/dryvist/ansible-proxmox-apps/issues/3022)) ([fe27d3b](https://github.com/dryvist/ansible-proxmox-apps/commit/fe27d3b2d1be562990852276622bccd4d4a46af2))
* **ntfy:** rate-limit repeat alert articles and close only bridge-opened tickets ([#3010](https://github.com/dryvist/ansible-proxmox-apps/issues/3010)) ([93a9664](https://github.com/dryvist/ansible-proxmox-apps/commit/93a96646aa7e854fddc68d49018d44053f775af8))
* **prometheus:** derive Mac scrape targets from published workstations ([#3009](https://github.com/dryvist/ansible-proxmox-apps/issues/3009)) ([50f6ffe](https://github.com/dryvist/ansible-proxmox-apps/commit/50f6ffe66c4931b9f95d9ae0d9f8eba76761b2fb))
* **proxmox_backup_server:** datastore jobs, PVE token and status file ([#3033](https://github.com/dryvist/ansible-proxmox-apps/issues/3033)) ([5fcce15](https://github.com/dryvist/ansible-proxmox-apps/commit/5fcce154c714646ce7aad829b9f83030ee153161))
* **timers:** move backup and PBS jobs into the UTC maintenance window ([#3045](https://github.com/dryvist/ansible-proxmox-apps/issues/3045)) ([a2188ed](https://github.com/dryvist/ansible-proxmox-apps/commit/a2188ed30f7b0cd0546f02fb5a92da7616a8cb5d))


### Bug Fixes

* **cribl_stream:** set ClickHouse LLM output format and code-function fields ([#3025](https://github.com/dryvist/ansible-proxmox-apps/issues/3025)) ([453b055](https://github.com/dryvist/ansible-proxmox-apps/commit/453b05524bb768ec61291bcdae4212bdc88c64fa))
* **cribl_stream:** use the ClickHouse format enum value ([#3026](https://github.com/dryvist/ansible-proxmox-apps/issues/3026)) ([9d15a46](https://github.com/dryvist/ansible-proxmox-apps/commit/9d15a46140c78fa27e2c392c12a075f249d63f7c))
* **cribl_stream:** wire ClickHouse ingest secret domain and fix LLM field maps ([#3018](https://github.com/dryvist/ansible-proxmox-apps/issues/3018)) ([b156a17](https://github.com/dryvist/ansible-proxmox-apps/commit/b156a17e6efb10bd4f3566bad46dba9a7d5f5de4))
* **deps:** pin dryvist.secrets_management to v0.46.0 ([#3034](https://github.com/dryvist/ansible-proxmox-apps/issues/3034)) ([d0c2804](https://github.com/dryvist/ansible-proxmox-apps/commit/d0c280493e08c4e612c70046408ddcb404c78e05))
* **deps:** pin dryvist.secrets_management v0.41.1 ([#3013](https://github.com/dryvist/ansible-proxmox-apps/issues/3013)) ([9d88c0f](https://github.com/dryvist/ansible-proxmox-apps/commit/9d88c0faeac9048f1ebd559d42af2278dfbfbf09))
* **deps:** pin homelab-contracts to v5.21.0 ([#3012](https://github.com/dryvist/ansible-proxmox-apps/issues/3012)) ([b3c60ad](https://github.com/dryvist/ansible-proxmox-apps/commit/b3c60add6383ead77e5abe1d7f66a3a9172d2bee))
* **github_runner:** reuse the pinned runner image and allow a slow pull ([#3014](https://github.com/dryvist/ansible-proxmox-apps/issues/3014)) ([4f67acc](https://github.com/dryvist/ansible-proxmox-apps/commit/4f67acc15f84db368b3eff1052f7bbfd2f7c593c))
* **homarr:** accept the session user id returned by homarr v2.7 ([#3048](https://github.com/dryvist/ansible-proxmox-apps/issues/3048)) ([d69ddc2](https://github.com/dryvist/ansible-proxmox-apps/commit/d69ddc21ecf74593f19c70ee39c9cad49203330a))
* **homebox:** derive sign-up state from a first-account flag ([#3029](https://github.com/dryvist/ansible-proxmox-apps/issues/3029)) ([af64aa5](https://github.com/dryvist/ansible-proxmox-apps/commit/af64aa5c106555a472084c1529a99f0bd96b8194))
* **homebox:** report the API key mint and publish as changed ([#3035](https://github.com/dryvist/ansible-proxmox-apps/issues/3035)) ([7f5f76d](https://github.com/dryvist/ansible-proxmox-apps/commit/7f5f76d3b6481caeba4b0f1bfd0da1b05d15b1a4))
* **inventory:** derive llm_gpu_classify_group from the llm-gpu-classify tag ([#3037](https://github.com/dryvist/ansible-proxmox-apps/issues/3037)) ([8fc2a0d](https://github.com/dryvist/ansible-proxmox-apps/commit/8fc2a0d43e5af9bf02b6fe701361e09fd0ee8fbe))
* **inventory:** exclude guests whose host key is published in more than one guest map ([#3042](https://github.com/dryvist/ansible-proxmox-apps/issues/3042)) ([4adb723](https://github.com/dryvist/ansible-proxmox-apps/commit/4adb723af4dca0330400e77a16e060747612e4bf))
* **inventory:** treat a guest key as ambiguous only when it names different vmids ([#3044](https://github.com/dryvist/ansible-proxmox-apps/issues/3044)) ([a56da03](https://github.com/dryvist/ansible-proxmox-apps/commit/a56da036d37ef5635c4ec4f5969dab3a47b8a401))
* **nautobot:** add the local API target instead of resolving tofu inventory in the token one-off ([#3041](https://github.com/dryvist/ansible-proxmox-apps/issues/3041)) ([4d821d1](https://github.com/dryvist/ansible-proxmox-apps/commit/4d821d14934982acd5ff8700fcc365fd6a104179))
* **object_storage:** expire delete markers on the backups bucket ([#3023](https://github.com/dryvist/ansible-proxmox-apps/issues/3023)) ([ae21b8f](https://github.com/dryvist/ansible-proxmox-apps/commit/ae21b8fced894670c1ef0cf6960608d39bb1fe50))
* **prometheus:** label secondary-GPU DCGM targets by group ([#3030](https://github.com/dryvist/ansible-proxmox-apps/issues/3030)) ([2adb523](https://github.com/dryvist/ansible-proxmox-apps/commit/2adb523571573a647a01f4390379f335a6e52f5d))
* **proxmox_backup_server:** find snapshots by the index.json.blob manifest ([#3049](https://github.com/dryvist/ansible-proxmox-apps/issues/3049)) ([74191c1](https://github.com/dryvist/ansible-proxmox-apps/commit/74191c13a844be897052b8e3e3d748ed7600ffec))
* **proxmox_backup_server:** skip the status timer enable in check mode on a fresh host ([#3038](https://github.com/dryvist/ansible-proxmox-apps/issues/3038)) ([0b54e1c](https://github.com/dryvist/ansible-proxmox-apps/commit/0b54e1c189d64d816d9a3a4fa9ae2c5012f875ab))
* **renovate:** give Technitium its own PR by dependency name ([#3008](https://github.com/dryvist/ansible-proxmox-apps/issues/3008)) ([d23b7ac](https://github.com/dryvist/ansible-proxmox-apps/commit/d23b7ac32292f76fbc49f67e600c5598916b6559))
* **restic:** set a cache directory for backup and check units ([#3028](https://github.com/dryvist/ansible-proxmox-apps/issues/3028)) ([7ae1ec1](https://github.com/dryvist/ansible-proxmox-apps/commit/7ae1ec17d4bcefabda5bc50b573717088c5eb663))
* **run-ansible:** pass Ansible a comma-only limit ([#3016](https://github.com/dryvist/ansible-proxmox-apps/issues/3016)) ([aab800c](https://github.com/dryvist/ansible-proxmox-apps/commit/aab800cbe921070339ca2037ed02695ff585e6e2))

## [5.10.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.9.0...v5.10.0) (2026-10-25)


### Features

* add DHCP guest name forwarding ([19aa9d0](https://github.com/dryvist/ansible-proxmox-apps/commit/19aa9d090d7181efb755614242bf1047fc3171d4))
* **cribl_stream:** copy AI session events to ClickHouse llm tables ([#3006](https://github.com/dryvist/ansible-proxmox-apps/issues/3006)) ([100403a](https://github.com/dryvist/ansible-proxmox-apps/commit/100403addf0cfb1ccffe5ee972c3190c4042f762))
* **hatchet:** add the hatchet_docker batch workflow role ([#2994](https://github.com/dryvist/ansible-proxmox-apps/issues/2994)) ([10742c1](https://github.com/dryvist/ansible-proxmox-apps/commit/10742c1eaf6557134302a90396b02ec0583c1693))
* **prometheus:** load the pinned homelab rule files ([#2995](https://github.com/dryvist/ansible-proxmox-apps/issues/2995)) ([b339c47](https://github.com/dryvist/ansible-proxmox-apps/commit/b339c47fa9ffcd4f9c952a4f9b649b559bcc3bb4))
* **prometheus:** scrape both Macs with accelerator role labels ([#2993](https://github.com/dryvist/ansible-proxmox-apps/issues/2993)) ([e044a10](https://github.com/dryvist/ansible-proxmox-apps/commit/e044a10df9bfa61bded8767a1cb984a9c3a710a9))
* **prometheus:** scrape DCGM on every nvidia-gpu tagged guest ([#2988](https://github.com/dryvist/ansible-proxmox-apps/issues/2988)) ([a24781a](https://github.com/dryvist/ansible-proxmox-apps/commit/a24781aa6d09be4e10de25a7218b7a4afa23da74))
* **prometheus:** send remote_write through the remote-write front door ([#3002](https://github.com/dryvist/ansible-proxmox-apps/issues/3002)) ([c09f26b](https://github.com/dryvist/ansible-proxmox-apps/commit/c09f26beabdb1c6c278855a66026c16ee8cb759b))
* route DHCP guest FQDNs to the gateway ([#2980](https://github.com/dryvist/ansible-proxmox-apps/issues/2980)) ([19aa9d0](https://github.com/dryvist/ansible-proxmox-apps/commit/19aa9d090d7181efb755614242bf1047fc3171d4))
* **upgrade:** upgrade guests on every scheduled run ([#2964](https://github.com/dryvist/ansible-proxmox-apps/issues/2964)) ([a12be94](https://github.com/dryvist/ansible-proxmox-apps/commit/a12be94feaf77aeb9906c3ec133185ebacf6b17d))


### Bug Fixes

* **apt_cacher_ng:** allow HTTPS tunnels to the ntfy apt repo ([#2981](https://github.com/dryvist/ansible-proxmox-apps/issues/2981)) ([714a049](https://github.com/dryvist/ansible-proxmox-apps/commit/714a049d26c9d3fd2bac27e6e61d5aad214019be))
* **ci:** use shared Molecule workflow for apps ([448d935](https://github.com/dryvist/ansible-proxmox-apps/commit/448d93572ce3325eceef9515d7e83c8444eafb70))
* fetch the media stack from its pinned commit ([#2977](https://github.com/dryvist/ansible-proxmox-apps/issues/2977)) ([d0dad35](https://github.com/dryvist/ansible-proxmox-apps/commit/d0dad3519735549b2fb394f78813ab85ed66c198))
* **homebox:** close registration after the first account ([#2998](https://github.com/dryvist/ansible-proxmox-apps/issues/2998)) ([3af9e28](https://github.com/dryvist/ansible-proxmox-apps/commit/3af9e286efe4404c5ac30c9413dbbf1aa7009091))
* include Homebox runs in apt proxy setup ([7bb2abb](https://github.com/dryvist/ansible-proxmox-apps/commit/7bb2abb1849880bf146e6c3f504f58425d3058ee))
* **mssql_docker:** index the existence check with a named loop index ([#2982](https://github.com/dryvist/ansible-proxmox-apps/issues/2982)) ([5cafa2f](https://github.com/dryvist/ansible-proxmox-apps/commit/5cafa2f03e781e39e568ba5da6ceab4c065f2e0c))
* **postgres:** check archive_mode after the archiving restart ([#2983](https://github.com/dryvist/ansible-proxmox-apps/issues/2983)) ([fbe99ea](https://github.com/dryvist/ansible-proxmox-apps/commit/fbe99eadfb6b15e5663d07f0194aa28e2e769a39))
* probe Homebox API health endpoints ([#2991](https://github.com/dryvist/ansible-proxmox-apps/issues/2991)) ([6fc3ed4](https://github.com/dryvist/ansible-proxmox-apps/commit/6fc3ed4193f314c0cf1fcad39c8d1a3025f46873))
* publish backup secret domains to app hosts ([#2976](https://github.com/dryvist/ansible-proxmox-apps/issues/2976)) ([5ebe218](https://github.com/dryvist/ansible-proxmox-apps/commit/5ebe2188d6e1282a5bd8f98333a05b60e6b5c9a1))
* reject inventory without managed guests ([#2973](https://github.com/dryvist/ansible-proxmox-apps/issues/2973)) ([b737336](https://github.com/dryvist/ansible-proxmox-apps/commit/b7373367c71d3501f56eb7551d5ecf175e6e17b5))
* **renovate:** give Technitium updates their own PR ([#3003](https://github.com/dryvist/ansible-proxmox-apps/issues/3003)) ([03d09ed](https://github.com/dryvist/ansible-proxmox-apps/commit/03d09ed60334ac80a4bdac7c65ee62b58e095e6e))
* **renovate:** track app dependency pins ([88fc95e](https://github.com/dryvist/ansible-proxmox-apps/commit/88fc95e95fca6e8e48e06c653c3d28ef03782d32))
* **status:** probe catalog services through public ingress ([f942ec2](https://github.com/dryvist/ansible-proxmox-apps/commit/f942ec225777c290ea8065a003614b0074bed901))
* **status:** use public ingress URLs for Gatus catalog probes ([#2968](https://github.com/dryvist/ansible-proxmox-apps/issues/2968)) ([f942ec2](https://github.com/dryvist/ansible-proxmox-apps/commit/f942ec225777c290ea8065a003614b0074bed901))
* track released versions for Git collections ([#2979](https://github.com/dryvist/ansible-proxmox-apps/issues/2979)) ([b9dd490](https://github.com/dryvist/ansible-proxmox-apps/commit/b9dd490957ed38042d34f593d848e73a678b3759))
* **upgrade:** run distribution upgrades asynchronously ([#2969](https://github.com/dryvist/ansible-proxmox-apps/issues/2969)) ([2dc25e5](https://github.com/dryvist/ansible-proxmox-apps/commit/2dc25e5582469ecee041afd31f498b11179d81d3))

## [5.9.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.8.1...v5.9.0) (2026-10-23)


### Features

* **grafana_stack:** add PVE host load alert ([#2944](https://github.com/dryvist/ansible-proxmox-apps/issues/2944)) ([416f063](https://github.com/dryvist/ansible-proxmox-apps/commit/416f063090e0fa2d7b9c6d569c59c3372032b83f))
* **grafana_stack:** add PVE quorum alert ([#2945](https://github.com/dryvist/ansible-proxmox-apps/issues/2945)) ([54f765a](https://github.com/dryvist/ansible-proxmox-apps/commit/54f765ac6784f1ac5c04ec2cc5b33a0e4aab83b0))
* **homebox:** deploy Homebox as a native service with restic backups ([#2965](https://github.com/dryvist/ansible-proxmox-apps/issues/2965)) ([eb5d9aa](https://github.com/dryvist/ansible-proxmox-apps/commit/eb5d9aaf14e2bf5e74d8df114e5467fc33f8ad94))
* publish run-level converge counts ([#2947](https://github.com/dryvist/ansible-proxmox-apps/issues/2947)) ([d2b1799](https://github.com/dryvist/ansible-proxmox-apps/commit/d2b1799b917010b8e894bd18381c641934a522b7))
* support per-bucket object storage IAM roles ([#2951](https://github.com/dryvist/ansible-proxmox-apps/issues/2951)) ([d3bd735](https://github.com/dryvist/ansible-proxmox-apps/commit/d3bd735ce0b857f40880d709e43a4feafd470abb))


### Bug Fixes

* disable console streaming targets by default ([#2953](https://github.com/dryvist/ansible-proxmox-apps/issues/2953)) ([1e6c9f1](https://github.com/dryvist/ansible-proxmox-apps/commit/1e6c9f16ccfdd24fbb9bc2fa2a6d6b710c81ac0a))
* **grafana_stack:** cover guest filesystem usage ([#2948](https://github.com/dryvist/ansible-proxmox-apps/issues/2948)) ([50bbe43](https://github.com/dryvist/ansible-proxmox-apps/commit/50bbe437120a804b44ecbe052839a32a0f9fd18b))
* **grafana_stack:** include guest filesystem thresholds ([50bbe43](https://github.com/dryvist/ansible-proxmox-apps/commit/50bbe437120a804b44ecbe052839a32a0f9fd18b))
* **ntfy:** point platform alerts at the homelab_ops webhook field ([#2952](https://github.com/dryvist/ansible-proxmox-apps/issues/2952)) ([ab4396f](https://github.com/dryvist/ansible-proxmox-apps/commit/ab4396f2d16f208ee0efda2e6a63cba12ff0f842))
* **ntfy:** use guarded Docker restart handler ([#2963](https://github.com/dryvist/ansible-proxmox-apps/issues/2963)) ([ad82c63](https://github.com/dryvist/ansible-proxmox-apps/commit/ad82c6363a2151234b4dcfb3e6cbb86d61709e96))
* **ntp:** validate staged config in check mode ([#2950](https://github.com/dryvist/ansible-proxmox-apps/issues/2950)) ([b0d3089](https://github.com/dryvist/ansible-proxmox-apps/commit/b0d3089db51e8ddd9f4c844e2b6fbd2042cf9ef8))
* **openproject:** read signing key from prefetched secrets ([#2949](https://github.com/dryvist/ansible-proxmox-apps/issues/2949)) ([c70b45f](https://github.com/dryvist/ansible-proxmox-apps/commit/c70b45f19263b14043166b3fac3ae435f665f6c0))
* **phpipam:** pin www and cron images by digest ([#2955](https://github.com/dryvist/ansible-proxmox-apps/issues/2955)) ([ef5ed05](https://github.com/dryvist/ansible-proxmox-apps/commit/ef5ed053f537ce04a5ba2198fc1f3b50c4a7795a))

## [5.8.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.8.0...v5.8.1) (2026-10-21)


### Bug Fixes

* **status_stack:** persist Gatus alert state ([#2943](https://github.com/dryvist/ansible-proxmox-apps/issues/2943)) ([dc638ab](https://github.com/dryvist/ansible-proxmox-apps/commit/dc638ab4c8343e09743f76e67fd8b2b1bd0b300c))

## [5.8.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.7.22...v5.8.0) (2026-10-21)


### Features

* **idrac-kvm:** read target credentials from OpenBao ([#2938](https://github.com/dryvist/ansible-proxmox-apps/issues/2938)) ([2d99957](https://github.com/dryvist/ansible-proxmox-apps/commit/2d99957c1870f5f8eabde7ffcfda60dcd0f33412))

## [5.7.22](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.7.21...v5.7.22) (2026-10-21)


### Bug Fixes

* **mssql_docker:** map sample backup files and guard check mode ([#2934](https://github.com/dryvist/ansible-proxmox-apps/issues/2934)) ([e50f5f6](https://github.com/dryvist/ansible-proxmox-apps/commit/e50f5f6362c13f7791d24533e5af072d608f62a1))

## [5.7.21](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.7.20...v5.7.21) (2026-10-21)


### Bug Fixes

* **docker_engine:** configure daemon before install ([#2931](https://github.com/dryvist/ansible-proxmox-apps/issues/2931)) ([84f719c](https://github.com/dryvist/ansible-proxmox-apps/commit/84f719cc4342ef8b9b7595d1833831cd2197a2e4))

## [5.7.20](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.7.19...v5.7.20) (2026-10-21)


### Bug Fixes

* **homeassistant:** poll the compose deploy past the task timeout ([#2928](https://github.com/dryvist/ansible-proxmox-apps/issues/2928)) ([a9606c2](https://github.com/dryvist/ansible-proxmox-apps/commit/a9606c29ff37808f446d576e5475c41ebe782da3))

## [5.7.19](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.7.18...v5.7.19) (2026-10-21)


### Bug Fixes

* **mssql_docker:** fetch the Northwind script from a pinned repository commit ([#2919](https://github.com/dryvist/ansible-proxmox-apps/issues/2919)) ([7c54a33](https://github.com/dryvist/ansible-proxmox-apps/commit/7c54a33097418c98a2ea3401aee45888d3194d0c))
* **site:** bound the media child converge by the Semaphore rail ([#2921](https://github.com/dryvist/ansible-proxmox-apps/issues/2921)) ([042484f](https://github.com/dryvist/ansible-proxmox-apps/commit/042484f489ff135240f8231ca1ce82f549995cf2))
* skip check-mode first-install steps in nautobot, zammad and docker_engine ([#2923](https://github.com/dryvist/ansible-proxmox-apps/issues/2923)) ([c0eb48b](https://github.com/dryvist/ansible-proxmox-apps/commit/c0eb48bd99abf6bb37b6908ca195f830a340e4fa))
* skip check-mode service steps for first installs ([#2917](https://github.com/dryvist/ansible-proxmox-apps/issues/2917)) ([e0499d6](https://github.com/dryvist/ansible-proxmox-apps/commit/e0499d66e28742608046107d5702158860cf9e90))
* **verify-grafana-dashboards:** parse rule timestamps without backreferences ([#2925](https://github.com/dryvist/ansible-proxmox-apps/issues/2925)) ([51b4445](https://github.com/dryvist/ansible-proxmox-apps/commit/51b4445792ad714e6f940d71ab23e9b783f60f1f))

## [5.7.18](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.7.17...v5.7.18) (2026-10-21)


### Bug Fixes

* **n8n_docker:** point the seed workflow at the router under ingress_domain ([#2918](https://github.com/dryvist/ansible-proxmox-apps/issues/2918)) ([e4ed9bd](https://github.com/dryvist/ansible-proxmox-apps/commit/e4ed9bd0ea63f2d572c9b2b955df70819e404d6f))

## [5.7.17](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.7.16...v5.7.17) (2026-10-21)


### Bug Fixes

* **syslog_forwarder:** skip rsyslog service steps for a previewed install ([#2914](https://github.com/dryvist/ansible-proxmox-apps/issues/2914)) ([26a3ecb](https://github.com/dryvist/ansible-proxmox-apps/commit/26a3ecba5f208db1ccd5cb9ac3dc8536fa2af2e0))

## [5.7.16](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.7.15...v5.7.16) (2026-10-21)


### Bug Fixes

* **node_exporter:** skip service steps for a missing unit in check mode ([#2911](https://github.com/dryvist/ansible-proxmox-apps/issues/2911)) ([ca1ec07](https://github.com/dryvist/ansible-proxmox-apps/commit/ca1ec07687250da8a4fbd7b13bd4a86f2b6ab9d1))

## [5.7.15](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.7.14...v5.7.15) (2026-10-21)


### Bug Fixes

* **homarr:** skip converger output consumers in check mode ([#2908](https://github.com/dryvist/ansible-proxmox-apps/issues/2908)) ([1ea2e22](https://github.com/dryvist/ansible-proxmox-apps/commit/1ea2e22d164d54b1d01ec83b5a376eab80156355))
* **scripts:** sync the media submodule before the dirty-tree guard ([#2905](https://github.com/dryvist/ansible-proxmox-apps/issues/2905)) ([67fe475](https://github.com/dryvist/ansible-proxmox-apps/commit/67fe4759827863488e601c0cd6d0e819140f20bd))

## [5.7.14](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.7.13...v5.7.14) (2026-10-21)


### Bug Fixes

* gate check-mode binary installs on guest state ([#2904](https://github.com/dryvist/ansible-proxmox-apps/issues/2904)) ([5324392](https://github.com/dryvist/ansible-proxmox-apps/commit/5324392105fa58a3ec174866d919e1290c34dde9))

## [5.7.13](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.7.12...v5.7.13) (2026-10-21)


### Bug Fixes

* **unpoller:** skip the check-mode binary install until the binary exists ([#2901](https://github.com/dryvist/ansible-proxmox-apps/issues/2901)) ([46f4d13](https://github.com/dryvist/ansible-proxmox-apps/commit/46f4d138dfa7806c5370912e24923a8276335217))

## [5.7.12](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.7.11...v5.7.12) (2026-10-21)


### Bug Fixes

* **node_exporter:** gate check-mode unpack and install on guest state ([#2898](https://github.com/dryvist/ansible-proxmox-apps/issues/2898)) ([d272da6](https://github.com/dryvist/ansible-proxmox-apps/commit/d272da65b8c06c5219d17d5806b31a817e01e6d3))

## [5.7.11](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.7.10...v5.7.11) (2026-10-21)


### Bug Fixes

* **node_exporter:** stage releases from a recorded per-host fact ([#2894](https://github.com/dryvist/ansible-proxmox-apps/issues/2894)) ([b6bcc2b](https://github.com/dryvist/ansible-proxmox-apps/commit/b6bcc2ba7f24be1ef7620f3db2d4d04041cb4698))

## [5.7.10](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.7.9...v5.7.10) (2026-10-21)


### Bug Fixes

* **nautobot:** skip the export schedule assertion in check mode ([#2886](https://github.com/dryvist/ansible-proxmox-apps/issues/2886)) ([a126179](https://github.com/dryvist/ansible-proxmox-apps/commit/a12617935a081a4f22f43f7b93e985d9837b95dd))
* skip write-result assertions in check mode ([#2889](https://github.com/dryvist/ansible-proxmox-apps/issues/2889)) ([9db2894](https://github.com/dryvist/ansible-proxmox-apps/commit/9db289492655967c1246b276558c024ebcf2acbd))

## [5.7.9](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.7.8...v5.7.9) (2026-10-21)


### Bug Fixes

* **site:** report media-stack child stderr and rc ([#2885](https://github.com/dryvist/ansible-proxmox-apps/issues/2885)) ([d73ba6f](https://github.com/dryvist/ansible-proxmox-apps/commit/d73ba6f916fb22524bef44c4c3576b2874024425))

## [5.7.8](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.7.7...v5.7.8) (2026-10-21)


### Bug Fixes

* guard check-mode unarchive steps on their staging results ([#2882](https://github.com/dryvist/ansible-proxmox-apps/issues/2882)) ([4fa8522](https://github.com/dryvist/ansible-proxmox-apps/commit/4fa8522e99965c9e9d7621927fd2499b3bed91a1))

## [5.7.7](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.7.6...v5.7.7) (2026-10-21)


### Bug Fixes

* **homarr:** skip post-upgrade assertion in check mode ([#2874](https://github.com/dryvist/ansible-proxmox-apps/issues/2874)) ([f428fc3](https://github.com/dryvist/ansible-proxmox-apps/commit/f428fc3a6d651820b9cdd16c4c691745fe47fced))
* **postgres:** read pgBackRest S3 inputs from OpenBao domain ([#2878](https://github.com/dryvist/ansible-proxmox-apps/issues/2878)) ([b14a615](https://github.com/dryvist/ansible-proxmox-apps/commit/b14a6155298575f2ba2ad846205eaadc30c61629))
* stage pinned app assets and run read-only checks in check mode ([#2873](https://github.com/dryvist/ansible-proxmox-apps/issues/2873)) ([8a83a93](https://github.com/dryvist/ansible-proxmox-apps/commit/8a83a93e741cfeee4cf983d622cd3ca474b0dab8))

## [5.7.6](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.7.5...v5.7.6) (2026-10-20)


### Bug Fixes

* **nautobot:** skip seed kinds with absent sources ([#2872](https://github.com/dryvist/ansible-proxmox-apps/issues/2872)) ([ded0c11](https://github.com/dryvist/ansible-proxmox-apps/commit/ded0c1177a7522f5ed3f329d38be0d3564147396))
* **site:** prefetch secrets for media-only limits ([#2875](https://github.com/dryvist/ansible-proxmox-apps/issues/2875)) ([3fdd287](https://github.com/dryvist/ansible-proxmox-apps/commit/3fdd287724e9033934afb5b1e256ebd3c711d259))

## [5.7.5](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.7.4...v5.7.5) (2026-10-20)


### Bug Fixes

* **baseline:** forward OS logs from every managed guest ([#2868](https://github.com/dryvist/ansible-proxmox-apps/issues/2868)) ([cfbdbd2](https://github.com/dryvist/ansible-proxmox-apps/commit/cfbdbd2e3ef635cb8430f30338a3ae9d6cc1e5c6))

## [5.7.4](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.7.3...v5.7.4) (2026-10-20)


### Bug Fixes

* accept direct probe hosts and mark 400 down ([#2867](https://github.com/dryvist/ansible-proxmox-apps/issues/2867)) ([83ae7f7](https://github.com/dryvist/ansible-proxmox-apps/commit/83ae7f7150dcee03e75ffb02048820c7b72da593))
* run remaining read-only probes in check mode ([#2866](https://github.com/dryvist/ansible-proxmox-apps/issues/2866)) ([cde4a13](https://github.com/dryvist/ansible-proxmox-apps/commit/cde4a139b1ca75d4b2ddbcdbb5f30f94622e139c))

## [5.7.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.7.2...v5.7.3) (2026-10-20)


### Bug Fixes

* run read-only probes in check mode ([#2863](https://github.com/dryvist/ansible-proxmox-apps/issues/2863)) ([11eee7c](https://github.com/dryvist/ansible-proxmox-apps/commit/11eee7cf1babbe85fc97a4c9c32eb71967cae5c8))

## [5.7.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.7.1...v5.7.2) (2026-10-20)


### Bug Fixes

* **syslog_forwarder:** enable TCP keepalive probes ([#2860](https://github.com/dryvist/ansible-proxmox-apps/issues/2860)) ([8c4794e](https://github.com/dryvist/ansible-proxmox-apps/commit/8c4794ecf53592517a2e9c3b01f0b93238314cd3))

## [5.7.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.7.0...v5.7.1) (2026-10-20)


### Bug Fixes

* **cribl_stream:** run the declared admin login probe in check mode ([#2855](https://github.com/dryvist/ansible-proxmox-apps/issues/2855)) ([d3aca23](https://github.com/dryvist/ansible-proxmox-apps/commit/d3aca2360f7e2ede01ac5474d8f25379056919e5))
* **grafana_stack:** delete the Git mirror rules when no mirror is inventoried ([#2852](https://github.com/dryvist/ansible-proxmox-apps/issues/2852)) ([f754e4f](https://github.com/dryvist/ansible-proxmox-apps/commit/f754e4fe2b4ec3b0116e8333b1b1d0f9bd4ce7b6))

## [5.7.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.6.11...v5.7.0) (2026-10-20)


### Features

* **cribl_stream:** emit individual Grafana alert events ([#2840](https://github.com/dryvist/ansible-proxmox-apps/issues/2840)) ([647229d](https://github.com/dryvist/ansible-proxmox-apps/commit/647229d3bee32e3661105854bee723aacebf597f))


### Bug Fixes

* **cribl_stream:** make the GitHub Actions collector opt-in ([#2850](https://github.com/dryvist/ansible-proxmox-apps/issues/2850)) ([6611922](https://github.com/dryvist/ansible-proxmox-apps/commit/66119220defa09851dd8826d083d11a6a71839a9))
* **cribl_stream:** run the admin login probes under --check ([#2847](https://github.com/dryvist/ansible-proxmox-apps/issues/2847)) ([3f1ebfa](https://github.com/dryvist/ansible-proxmox-apps/commit/3f1ebfafffbc00cf9bc2a221a201e4aad063698b))
* **cribl:** strip ANSI CSI sequences from Splunk logs ([#2843](https://github.com/dryvist/ansible-proxmox-apps/issues/2843)) ([d9f2921](https://github.com/dryvist/ansible-proxmox-apps/commit/d9f29219046eca6a1d7783358799b87b8d94274f))
* **glance:** scope glance to the apps secret domain ([#2832](https://github.com/dryvist/ansible-proxmox-apps/issues/2832)) ([0c83859](https://github.com/dryvist/ansible-proxmox-apps/commit/0c83859220f694b4b1864d40d3bce763109bc1fe))
* **grafana_stack:** enable SQLite WAL retries ([#2841](https://github.com/dryvist/ansible-proxmox-apps/issues/2841)) ([b980ca9](https://github.com/dryvist/ansible-proxmox-apps/commit/b980ca96e5510df54a3da034d2ecd9d6a693496a))
* **grafana_stack:** gate Git mirror alerts on inventory ([#2849](https://github.com/dryvist/ansible-proxmox-apps/issues/2849)) ([2ec89d8](https://github.com/dryvist/ansible-proxmox-apps/commit/2ec89d8b828ff9a0a6eb36178112e1cbb751673b))
* **grafana_stack:** preview community dashboard downloads in check mode ([3e04a30](https://github.com/dryvist/ansible-proxmox-apps/commit/3e04a30490fe25bf1305a0f6a26a50fd29866a09))
* **grafana_stack:** preview dashboard downloads in check mode ([#2845](https://github.com/dryvist/ansible-proxmox-apps/issues/2845)) ([3e04a30](https://github.com/dryvist/ansible-proxmox-apps/commit/3e04a30490fe25bf1305a0f6a26a50fd29866a09))
* **grafana_stack:** separate eval errors from rejection alerts ([#2836](https://github.com/dryvist/ansible-proxmox-apps/issues/2836)) ([21c5d17](https://github.com/dryvist/ansible-proxmox-apps/commit/21c5d174f492073fd425b18ddb58a9ce94ae9b30))
* **grafana_stack:** use Error for rule evaluation failures ([#2844](https://github.com/dryvist/ansible-proxmox-apps/issues/2844)) ([2dae75a](https://github.com/dryvist/ansible-proxmox-apps/commit/2dae75a90ad221a43d09bc151a19ba81f4a5c2a0))
* **grafana:** distinguish evaluation errors from condition alerts ([0c69d27](https://github.com/dryvist/ansible-proxmox-apps/commit/0c69d27a6c89f5b90a9075d338df5c54468ea68e))
* **grafana:** report query errors separately from rule conditions ([#2842](https://github.com/dryvist/ansible-proxmox-apps/issues/2842)) ([0c69d27](https://github.com/dryvist/ansible-proxmox-apps/commit/0c69d27a6c89f5b90a9075d338df5c54468ea68e))
* **grafana:** require populated labels for ZDR alerts ([#2835](https://github.com/dryvist/ansible-proxmox-apps/issues/2835)) ([588d8f3](https://github.com/dryvist/ansible-proxmox-apps/commit/588d8f3803887c57daa59297d20f00a8d0bd012b))
* **traefik:** disable color in application logs ([#2839](https://github.com/dryvist/ansible-proxmox-apps/issues/2839)) ([bf4bdf1](https://github.com/dryvist/ansible-proxmox-apps/commit/bf4bdf1254d74c0fc23ebb7e87d026c4bfb40ab6))

## [5.6.11](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.6.10...v5.6.11) (2026-10-20)


### Bug Fixes

* **grafana_stack:** read OpenBao autopilot alerts from the active node ([#2830](https://github.com/dryvist/ansible-proxmox-apps/issues/2830)) ([75dcd3a](https://github.com/dryvist/ansible-proxmox-apps/commit/75dcd3ac99624d6aea6427175e8802f5c238ade8))
* **grafana:** run verifier API reads in check mode ([#2829](https://github.com/dryvist/ansible-proxmox-apps/issues/2829)) ([d17defc](https://github.com/dryvist/ansible-proxmox-apps/commit/d17defcfa2f1b911cae11af954a4ee2888eca86f))
* **homarr:** use upstream PCT connection ([#2831](https://github.com/dryvist/ansible-proxmox-apps/issues/2831)) ([fa31c63](https://github.com/dryvist/ansible-proxmox-apps/commit/fa31c639c2660043aa2c8fbbb3db2c3a19dff57d))

## [5.6.10](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.6.9...v5.6.10) (2026-10-20)


### Bug Fixes

* **postgres:** discover installed version for tagged runs ([#2828](https://github.com/dryvist/ansible-proxmox-apps/issues/2828)) ([f576949](https://github.com/dryvist/ansible-proxmox-apps/commit/f576949490e637ec36504ce507887648d8a35a03))

## [5.6.9](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.6.8...v5.6.9) (2026-10-20)


### Bug Fixes

* run read-only probes in check mode ([#2825](https://github.com/dryvist/ansible-proxmox-apps/issues/2825)) ([63ee551](https://github.com/dryvist/ansible-proxmox-apps/commit/63ee5514194cb8460cf9a5648d38560b35a8e1e5))
* **validate-pipeline:** fail when target containers are skipped ([#2821](https://github.com/dryvist/ansible-proxmox-apps/issues/2821)) ([944c578](https://github.com/dryvist/ansible-proxmox-apps/commit/944c5786b98635a5be06db554e71ac84f4aff85a))

## [5.6.8](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.6.7...v5.6.8) (2026-10-20)


### Bug Fixes

* **cribl_stream:** stage the pipeline render under check mode ([#2818](https://github.com/dryvist/ansible-proxmox-apps/issues/2818)) ([d7b30c9](https://github.com/dryvist/ansible-proxmox-apps/commit/d7b30c9a6495117fc083326eec903bac25951c59))
* **status_stack:** stage the AutoKuma render under check mode ([#2819](https://github.com/dryvist/ansible-proxmox-apps/issues/2819)) ([2afa5cd](https://github.com/dryvist/ansible-proxmox-apps/commit/2afa5cd1cdd5d2abf7239d1cfb8d5dcc30e4832c))

## [5.6.7](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.6.6...v5.6.7) (2026-10-20)


### Bug Fixes

* **ansible:** use supported modules and explicit fact access ([#2809](https://github.com/dryvist/ansible-proxmox-apps/issues/2809)) ([be039b8](https://github.com/dryvist/ansible-proxmox-apps/commit/be039b8d6a61bc649c434c204d90c0be42dac413))
* **docker_engine:** skip the service restart when check mode skipped the install ([#2814](https://github.com/dryvist/ansible-proxmox-apps/issues/2814)) ([fef4541](https://github.com/dryvist/ansible-proxmox-apps/commit/fef45417743fced26c288aa12d4d66d331f48944))
* **zammad:** run the package-state probes in check mode ([#2816](https://github.com/dryvist/ansible-proxmox-apps/issues/2816)) ([7296df9](https://github.com/dryvist/ansible-proxmox-apps/commit/7296df9c77973f62f9349c79fc020df2dc03014b))

## [5.6.6](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.6.5...v5.6.6) (2026-10-20)


### Bug Fixes

* **deps:** pin ansible-secrets-management to 5b2055c ([#2810](https://github.com/dryvist/ansible-proxmox-apps/issues/2810)) ([1d77ba3](https://github.com/dryvist/ansible-proxmox-apps/commit/1d77ba384b36b2f52f56f8ce9005ed14dcc32963))

## [5.6.5](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.6.4...v5.6.5) (2026-10-20)


### Bug Fixes

* **roles:** preview the Docker version read and the traefik install in check mode ([#2806](https://github.com/dryvist/ansible-proxmox-apps/issues/2806)) ([dca5794](https://github.com/dryvist/ansible-proxmox-apps/commit/dca57940e6d533629a172914d6512495f20938e2))
* **roles:** run remaining read-only probes in check mode ([#2803](https://github.com/dryvist/ansible-proxmox-apps/issues/2803)) ([2d025f2](https://github.com/dryvist/ansible-proxmox-apps/commit/2d025f287d51dc7fec2eb3c1008bdaa3a604e0c2))
* **technitium_install:** run the read-only API probes in check mode ([#2804](https://github.com/dryvist/ansible-proxmox-apps/issues/2804)) ([c24f241](https://github.com/dryvist/ansible-proxmox-apps/commit/c24f24187fe1b9f9dc41a2f4d843ce8ef25a3882))
* **zammad:** pin the current packager.io signing key ([#2805](https://github.com/dryvist/ansible-proxmox-apps/issues/2805)) ([6f398fc](https://github.com/dryvist/ansible-proxmox-apps/commit/6f398fc79842718e37db0597113a048ec69eb160))

## [5.6.4](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.6.3...v5.6.4) (2026-10-20)


### Bug Fixes

* **ansible:** declare persistent settings and guard check-mode tasks ([#2798](https://github.com/dryvist/ansible-proxmox-apps/issues/2798)) ([0c36b04](https://github.com/dryvist/ansible-proxmox-apps/commit/0c36b04f6f24787042256895a76b907543470789))

## [5.6.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.6.2...v5.6.3) (2026-10-20)


### Bug Fixes

* **deps:** require amazon.aws 11.3.0 without deprecated text imports ([#2794](https://github.com/dryvist/ansible-proxmox-apps/issues/2794)) ([f786328](https://github.com/dryvist/ansible-proxmox-apps/commit/f7863281114aad58cd3572010a740d4a7e6ccf9e))
* **roles:** stage controller downloads in check mode ([#2793](https://github.com/dryvist/ansible-proxmox-apps/issues/2793)) ([b9f631d](https://github.com/dryvist/ansible-proxmox-apps/commit/b9f631d4fa5137c11b1926956e3e2e15952f19d3))
* **technitium:** stage verified builds with rollback ([#2790](https://github.com/dryvist/ansible-proxmox-apps/issues/2790)) ([c082eb9](https://github.com/dryvist/ansible-proxmox-apps/commit/c082eb975760f2179b3ef03ae141037de917d2c5))
* **vikunja:** skip token publishing includes in check mode ([#2795](https://github.com/dryvist/ansible-proxmox-apps/issues/2795)) ([65aa59d](https://github.com/dryvist/ansible-proxmox-apps/commit/65aa59de309efd657ab9b493d10fa21dd7b736be))

## [5.6.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.6.1...v5.6.2) (2026-10-20)


### Bug Fixes

* include localhost in effective Ansible limits ([#2788](https://github.com/dryvist/ansible-proxmox-apps/issues/2788)) ([450105e](https://github.com/dryvist/ansible-proxmox-apps/commit/450105e59735336fe8bb80ea1cc523e0fac5d4e3))

## [5.6.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.6.0...v5.6.1) (2026-10-20)


### Bug Fixes

* **agent-sandbox:** scope credential tag to delivery tasks ([#2783](https://github.com/dryvist/ansible-proxmox-apps/issues/2783)) ([87bce2b](https://github.com/dryvist/ansible-proxmox-apps/commit/87bce2b8e4abcc4d9639ee0d577b1a3584c43d69))
* **agent-sandbox:** scope credential tag to role include ([87bce2b](https://github.com/dryvist/ansible-proxmox-apps/commit/87bce2b8e4abcc4d9639ee0d577b1a3584c43d69))
* **check-mode:** run read-only probes in check mode ([8adb314](https://github.com/dryvist/ansible-proxmox-apps/commit/8adb31488ff51fddcd2c26f1dcda81ea38430c29))
* **grafana:** keep comments outside Jinja assertions ([bba6cba](https://github.com/dryvist/ansible-proxmox-apps/commit/bba6cba629276f2d7af487047245952f5f921cd6))
* keep comments outside Grafana Jinja expressions ([#2781](https://github.com/dryvist/ansible-proxmox-apps/issues/2781)) ([bba6cba](https://github.com/dryvist/ansible-proxmox-apps/commit/bba6cba629276f2d7af487047245952f5f921cd6))
* **nautobot:** use parsed inventory from resolver ([ae4f8e3](https://github.com/dryvist/ansible-proxmox-apps/commit/ae4f8e3ef426e337f769d862b5ba48f12acb0b13))
* run read-only probes in check mode ([#2782](https://github.com/dryvist/ansible-proxmox-apps/issues/2782)) ([8adb314](https://github.com/dryvist/ansible-proxmox-apps/commit/8adb31488ff51fddcd2c26f1dcda81ea38430c29))
* use resolved inventory for Nautobot collections ([#2780](https://github.com/dryvist/ansible-proxmox-apps/issues/2780)) ([ae4f8e3](https://github.com/dryvist/ansible-proxmox-apps/commit/ae4f8e3ef426e337f769d862b5ba48f12acb0b13))

## [5.6.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.5.1...v5.6.0) (2026-10-19)


### Features

* **agent-sandbox:** ship the allow-list change log through the log pipeline ([#2774](https://github.com/dryvist/ansible-proxmox-apps/issues/2774)) ([9284665](https://github.com/dryvist/ansible-proxmox-apps/commit/9284665acefa32e2bd0a228253e609c3d6b894f9))


### Bug Fixes

* **agent-sandbox:** let check runs pass the operator allow-list ownership task ([#2771](https://github.com/dryvist/ansible-proxmox-apps/issues/2771)) ([4ad8c8d](https://github.com/dryvist/ansible-proxmox-apps/commit/4ad8c8d0b67b58e55d747c307b32ae814c9d0f01))
* **agent-sandbox:** scope S2S egress to Cribl Edge ([#2776](https://github.com/dryvist/ansible-proxmox-apps/issues/2776)) ([4afd042](https://github.com/dryvist/ansible-proxmox-apps/commit/4afd042aecc8c9a75e2ee6f24f4517d6e80fbecc))
* **deps:** bump the secrets-management collection pin ([#2769](https://github.com/dryvist/ansible-proxmox-apps/issues/2769)) ([dd7f67c](https://github.com/dryvist/ansible-proxmox-apps/commit/dd7f67c4e6898d874eead897a5b35c4aacb86f83))
* **deps:** bump the secrets-management collection pin ([#2772](https://github.com/dryvist/ansible-proxmox-apps/issues/2772)) ([74035c7](https://github.com/dryvist/ansible-proxmox-apps/commit/74035c760e6c4a1aa1343c48117e0623f39ad7fe))
* **deps:** pin the agent-sandbox image and dispatcher to 1.5.4 ([#2773](https://github.com/dryvist/ansible-proxmox-apps/issues/2773)) ([d835aea](https://github.com/dryvist/ansible-proxmox-apps/commit/d835aea497b0de77d8d9a90ac9ee19789a5c8204))

## [5.5.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.5.0...v5.5.1) (2026-10-19)


### Bug Fixes

* **agent-sandbox:** make operator allow-list updates reach Squid ([#2768](https://github.com/dryvist/ansible-proxmox-apps/issues/2768)) ([0aaf83c](https://github.com/dryvist/ansible-proxmox-apps/commit/0aaf83c19d7f1e513bca93e6e2147872cc27e082))

## [5.5.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.4.0...v5.5.0) (2026-10-18)


### Features

* **github-runner:** optional per-org review runner pools ([#2748](https://github.com/dryvist/ansible-proxmox-apps/issues/2748)) ([4602207](https://github.com/dryvist/ansible-proxmox-apps/commit/46022077fcfd243c1a89cbd09648cb4ee792da0a))
* **playbooks:** add monthly guest OS upgrade ([67e1a36](https://github.com/dryvist/ansible-proxmox-apps/commit/67e1a36f6aeff7bc308405f270223d7acb278ff5))
* **playbooks:** add monthly guest OS upgrade ([#2755](https://github.com/dryvist/ansible-proxmox-apps/issues/2755)) ([ce7d1e3](https://github.com/dryvist/ansible-proxmox-apps/commit/ce7d1e3a6bf3c3c392cd56f99402ffc0956e5893))
* **roles:** install the pinned OpenBao client for the sandbox dispatcher ([#2727](https://github.com/dryvist/ansible-proxmox-apps/issues/2727)) ([2b6dbdf](https://github.com/dryvist/ansible-proxmox-apps/commit/2b6dbdfec84077f24003341756aed6cadf93f28d))


### Bug Fixes

* **deps:** pin ansible-secrets-management to 36f9354 ([#2751](https://github.com/dryvist/ansible-proxmox-apps/issues/2751)) ([7212108](https://github.com/dryvist/ansible-proxmox-apps/commit/7212108cc60b8ab1c75a7bacaac1dbe2f7c987a2))
* **deps:** pin ansible-secrets-management to 6806548 ([#2746](https://github.com/dryvist/ansible-proxmox-apps/issues/2746)) ([c3c331b](https://github.com/dryvist/ansible-proxmox-apps/commit/c3c331b498d6e0650d15cb6cfc219479c29e5cd7))
* **deps:** pin ansible-secrets-management to 9fd0b5e ([#2749](https://github.com/dryvist/ansible-proxmox-apps/issues/2749)) ([b38ff02](https://github.com/dryvist/ansible-proxmox-apps/commit/b38ff0253e0da44ef531bd03003b87e678c9a8df))
* **deps:** pin dryvist.secrets_management to efdd85e ([#2744](https://github.com/dryvist/ansible-proxmox-apps/issues/2744)) ([337d563](https://github.com/dryvist/ansible-proxmox-apps/commit/337d563ac36e10a3e4e106327f4c69648d87a78f))
* **github_runner:** raise the runner container memory cap to 4g ([#2733](https://github.com/dryvist/ansible-proxmox-apps/issues/2733)) ([469aa9c](https://github.com/dryvist/ansible-proxmox-apps/commit/469aa9cdbc6a8bdba5c903175423be7b55503902))
* **roles:** download pinned dispatcher sources during check runs ([#2739](https://github.com/dryvist/ansible-proxmox-apps/issues/2739)) ([c13bb66](https://github.com/dryvist/ansible-proxmox-apps/commit/c13bb669091432f70232b822030cf2512aee77f7))
* **roles:** read the image task profiles during check runs ([#2741](https://github.com/dryvist/ansible-proxmox-apps/issues/2741)) ([61a0ec7](https://github.com/dryvist/ansible-proxmox-apps/commit/61a0ec7bfc51727056fe358221e690a2c0db99d9))
* **upgrade:** keep skipped guests in the play recap ([#2757](https://github.com/dryvist/ansible-proxmox-apps/issues/2757)) ([722b84e](https://github.com/dryvist/ansible-proxmox-apps/commit/722b84e91c4a1e71cfa032dfb0d2fab3c928572e))

## [5.4.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.3.0...v5.4.0) (2026-10-17)


### Features

* **agent_sandbox:** enable the operator allowlist command for the sandbox VM ([#2713](https://github.com/dryvist/ansible-proxmox-apps/issues/2713)) ([6c47cfa](https://github.com/dryvist/ansible-proxmox-apps/commit/6c47cfa5cd98f7659346a08bbb84101240509324))
* **cribl_packs:** read extra pack orgs from the environment and mint via the raw token endpoint ([#2675](https://github.com/dryvist/ansible-proxmox-apps/issues/2675)) ([6b3822a](https://github.com/dryvist/ansible-proxmox-apps/commit/6b3822abb78217b8c55ab075b55c87c883b70b75))
* **cribl_stream:** collect GitHub Actions telemetry for every enterprise org ([#2705](https://github.com/dryvist/ansible-proxmox-apps/issues/2705)) ([d3f2cfb](https://github.com/dryvist/ansible-proxmox-apps/commit/d3f2cfbb4a670b5f135115372b0b5e4ef9dc6695))
* **cribl_stream:** sample Phoenix traces by trace id ([#2697](https://github.com/dryvist/ansible-proxmox-apps/issues/2697)) ([f2ced13](https://github.com/dryvist/ansible-proxmox-apps/commit/f2ced13363a44a844a06763a8c28b7e26f27f94e))
* **dashboard_catalog:** probe the router readiness path on the status boards ([#2684](https://github.com/dryvist/ansible-proxmox-apps/issues/2684)) ([f3d6a43](https://github.com/dryvist/ansible-proxmox-apps/commit/f3d6a43a184cba4e47846c9779320ce3674d106f))
* **grafana:** add Git mirror sync alerts ([#2712](https://github.com/dryvist/ansible-proxmox-apps/issues/2712)) ([0e3b0d8](https://github.com/dryvist/ansible-proxmox-apps/commit/0e3b0d8f3263bc6cc672398fbe1519293d4a3aec))
* **inventory:** enable the phone-approved Authelia elevation clients ([434510a](https://github.com/dryvist/ansible-proxmox-apps/commit/434510ae3ef58fd1b84b5015bc745d98bb3705c3))
* **inventory:** enable the phone-approved Authelia elevation clients ([#2717](https://github.com/dryvist/ansible-proxmox-apps/issues/2717)) ([d4cec31](https://github.com/dryvist/ansible-proxmox-apps/commit/d4cec3134314e25e26f22c4f218f644b56f4305f))
* **inventory:** enable the phone-approved OpenBao elevation clients ([9b1856e](https://github.com/dryvist/ansible-proxmox-apps/commit/9b1856e3e00941294c6f2b2e16da34102f22b9d2))
* **inventory:** enable the phone-approved OpenBao elevation clients ([#2681](https://github.com/dryvist/ansible-proxmox-apps/issues/2681)) ([656c42a](https://github.com/dryvist/ansible-proxmox-apps/commit/656c42a8374f5fe621221cfb04eb56727f0f75aa))
* **inventory:** enable the phone-approved OpenBao elevation login ([6f8b268](https://github.com/dryvist/ansible-proxmox-apps/commit/6f8b268715efe4d9093c43da6ea4a68ecf0bb955))
* **inventory:** enable the phone-approved OpenBao elevation login ([#2720](https://github.com/dryvist/ansible-proxmox-apps/issues/2720)) ([2af7271](https://github.com/dryvist/ansible-proxmox-apps/commit/2af72719d819e9a9c9e7980ebc6b4e4bcaaf4279))
* **inventory:** read the trusted elevation secret from its dedicated path ([2083c68](https://github.com/dryvist/ansible-proxmox-apps/commit/2083c686b712b54889f4e401ed53484d3c60be05))
* **inventory:** read the trusted elevation secret from its dedicated path ([#2686](https://github.com/dryvist/ansible-proxmox-apps/issues/2686)) ([415d787](https://github.com/dryvist/ansible-proxmox-apps/commit/415d787f2c214bad69598806d9fb8dc3da100a2a))
* **postgres:** add a postgres_roles tag for Phase 4 role provisioning ([#2685](https://github.com/dryvist/ansible-proxmox-apps/issues/2685)) ([a1cb7c1](https://github.com/dryvist/ansible-proxmox-apps/commit/a1cb7c1db52be766c996a87d99055716ca70491c))
* **prometheus_stack:** scrape the Phoenix application metrics endpoint ([2a616e3](https://github.com/dryvist/ansible-proxmox-apps/commit/2a616e31565e40b4d98bc0c0e45a46395b623337))
* **prometheus_stack:** scrape the Phoenix application metrics endpoint ([#2677](https://github.com/dryvist/ansible-proxmox-apps/issues/2677)) ([8c695a8](https://github.com/dryvist/ansible-proxmox-apps/commit/8c695a8dfd87c35583f94caecfb0f2955ec6f485))
* **prometheus_stack:** scrape the Phoenix database exporter and alert on it ([b5de692](https://github.com/dryvist/ansible-proxmox-apps/commit/b5de692adcfdc010c31f03c8ec3746f6bb2ce235))
* **prometheus_stack:** scrape the Phoenix database exporter and alert on it ([#2683](https://github.com/dryvist/ansible-proxmox-apps/issues/2683)) ([7f4aa6f](https://github.com/dryvist/ansible-proxmox-apps/commit/7f4aa6fa6eb4ecc1e101b865400bdc33668c3fb3))
* route serving logs to timing source ([80a42df](https://github.com/dryvist/ansible-proxmox-apps/commit/80a42df98aa955f944888b42e30dad0ffd696cb9))
* scrape macmon metrics ([#2700](https://github.com/dryvist/ansible-proxmox-apps/issues/2700)) ([cd59fea](https://github.com/dryvist/ansible-proxmox-apps/commit/cd59fea6d5e9842986a3d536a98b53b78ed18da5))
* **serving:** route serving logs to the request timing source ([#2703](https://github.com/dryvist/ansible-proxmox-apps/issues/2703)) ([80a42df](https://github.com/dryvist/ansible-proxmox-apps/commit/80a42df98aa955f944888b42e30dad0ffd696cb9))
* **telemetry:** route bounded traces and GPU metrics ([#2701](https://github.com/dryvist/ansible-proxmox-apps/issues/2701)) ([ac3d648](https://github.com/dryvist/ansible-proxmox-apps/commit/ac3d6483c4252a7071a29478219b73f7c60b8d43))


### Bug Fixes

* **agent_sandbox:** fall back to the public GitHub origin when no Git mirror is published ([#2676](https://github.com/dryvist/ansible-proxmox-apps/issues/2676)) ([0126781](https://github.com/dryvist/ansible-proxmox-apps/commit/0126781ea468b7cecf9cbff02cab1f783a12dad7))
* **apt_cacher_ng:** allow the FlashInfer wheel index through the proxy ([#2702](https://github.com/dryvist/ansible-proxmox-apps/issues/2702)) ([c98b6f2](https://github.com/dryvist/ansible-proxmox-apps/commit/c98b6f22c5b2855ac843568d3ea56e5013e1674e))
* **apt_cacher_ng:** pass HTTPS tunnels through for the uv installer, Python package and model download hosts ([#2690](https://github.com/dryvist/ansible-proxmox-apps/issues/2690)) ([e53c159](https://github.com/dryvist/ansible-proxmox-apps/commit/e53c159db326ea770766c5d0df38115cb412e3fa))
* **cribl_stream:** drop contents from the GitHub Actions token request ([#2711](https://github.com/dryvist/ansible-proxmox-apps/issues/2711)) ([949146c](https://github.com/dryvist/ansible-proxmox-apps/commit/949146c517a36997c9bbdd359ed9e772ed642997))
* **cribl_stream:** read the telemetry owner list from the environment ([#2709](https://github.com/dryvist/ansible-proxmox-apps/issues/2709)) ([76fc3dd](https://github.com/dryvist/ansible-proxmox-apps/commit/76fc3ddec0b175feab9d80ea2279b629c7b586a9))
* **cribl_stream:** request no contents permission in the collector login ([949146c](https://github.com/dryvist/ansible-proxmox-apps/commit/949146c517a36997c9bbdd359ed9e772ed642997))
* **github_runner:** run read-only state checks during check runs ([#2715](https://github.com/dryvist/ansible-proxmox-apps/issues/2715)) ([bea2d35](https://github.com/dryvist/ansible-proxmox-apps/commit/bea2d35c7ce631135eaa948611a91019180b1f87))
* **github_runner:** run the read-only filesystem probes during check runs ([0935268](https://github.com/dryvist/ansible-proxmox-apps/commit/093526896acd94f79d318403aa29173f246f00f6))
* **inventory:** keep the phone-approved elevation flags off ([#2708](https://github.com/dryvist/ansible-proxmox-apps/issues/2708)) ([24e678f](https://github.com/dryvist/ansible-proxmox-apps/commit/24e678f6132dd33168188ab5a8a975492d5445fc))
* **inventory:** write and verify the pinned host keys during check runs ([#2714](https://github.com/dryvist/ansible-proxmox-apps/issues/2714)) ([623b19e](https://github.com/dryvist/ansible-proxmox-apps/commit/623b19e5d7c05550ada5c98f5da29770e6d3b33f))
* **nautobot:** source management command environment from a protected file ([10f777c](https://github.com/dryvist/ansible-proxmox-apps/commit/10f777cd9eec255994b2440e96fff3613cf3667a))
* **nautobot:** source management command environment from a protected file ([#2680](https://github.com/dryvist/ansible-proxmox-apps/issues/2680)) ([1815ab1](https://github.com/dryvist/ansible-proxmox-apps/commit/1815ab174df9c47b85b962c3a4e55b5d6c4cfdd8))
* **postgres:** run read-only probe commands in check mode ([529a66b](https://github.com/dryvist/ansible-proxmox-apps/commit/529a66b460e16f7c102f1bb82c83829ffff70681))
* **postgres:** run read-only probe commands in check mode ([#2688](https://github.com/dryvist/ansible-proxmox-apps/issues/2688)) ([c4cf342](https://github.com/dryvist/ansible-proxmox-apps/commit/c4cf34274465634125022f217b0f2ad5653f0467))
* **roles:** download pinned pack archives during check runs ([#2719](https://github.com/dryvist/ansible-proxmox-apps/issues/2719)) ([9c5d86f](https://github.com/dryvist/ansible-proxmox-apps/commit/9c5d86fbdff961dfe33449114f0d90dcf106e937))
* **roles:** skip runtime-only checks during check runs ([#2716](https://github.com/dryvist/ansible-proxmox-apps/issues/2716)) ([c84585c](https://github.com/dryvist/ansible-proxmox-apps/commit/c84585cf2cf92183079643041bd507c2d8c98234))

## [5.3.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.2.0...v5.3.0) (2026-10-14)


### Features

* **agent-sandbox:** add operator domain list and docs mount ([#2637](https://github.com/dryvist/ansible-proxmox-apps/issues/2637)) ([03d57b4](https://github.com/dryvist/ansible-proxmox-apps/commit/03d57b4b70f7e62587ed4ab389fe899582693238))
* **cribl:** authenticate the pack sync and page listings only while full ([#2648](https://github.com/dryvist/ansible-proxmox-apps/issues/2648)) ([6150acc](https://github.com/dryvist/ansible-proxmox-apps/commit/6150acc002191674fea408bd225a84e5139f7ca5))
* **git-mirror:** add read-only git mirror role ([#2636](https://github.com/dryvist/ansible-proxmox-apps/issues/2636)) ([888a552](https://github.com/dryvist/ansible-proxmox-apps/commit/888a5526c66b9f5c96b48bd05d9ada2cb00fc373))
* **nautobot:** converge server through collection role ([#2651](https://github.com/dryvist/ansible-proxmox-apps/issues/2651)) ([43e1ddf](https://github.com/dryvist/ansible-proxmox-apps/commit/43e1ddf5a96e2e7f58a1f0aaf0405c7a33c13f8c))
* **nautobot:** run the server role in install, migrate and config stages ([#2667](https://github.com/dryvist/ansible-proxmox-apps/issues/2667)) ([99a44f2](https://github.com/dryvist/ansible-proxmox-apps/commit/99a44f2a431ed4f82f5ee13b84a3fa27a5a654ab))
* **nautobot:** split the converge into tagged server and jobs parts ([7e08e99](https://github.com/dryvist/ansible-proxmox-apps/commit/7e08e9980e751ef2d9c31c7dda06c0340129d8dc))
* **nautobot:** split the converge into tagged server and jobs parts ([#2653](https://github.com/dryvist/ansible-proxmox-apps/issues/2653)) ([df38da0](https://github.com/dryvist/ansible-proxmox-apps/commit/df38da00d38de5dfcff2f71d2732b3d11beb35db))
* **postgres:** run the DR drill on the primary only and checksum key tables ([#2647](https://github.com/dryvist/ansible-proxmox-apps/issues/2647)) ([5154fe1](https://github.com/dryvist/ansible-proxmox-apps/commit/5154fe1768de27f8b6090996472f10512136e039))


### Bug Fixes

* **agent_sandbox:** export the mirror, Vikunja and Zammad endpoints to the dispatcher ([#2674](https://github.com/dryvist/ansible-proxmox-apps/issues/2674)) ([4e96399](https://github.com/dryvist/ansible-proxmox-apps/commit/4e96399630878ede70773b4b823b8f6f18099b98))
* **agent_sandbox:** export the repository owner denylist to the dispatcher ([#2672](https://github.com/dryvist/ansible-proxmox-apps/issues/2672)) ([cd07d45](https://github.com/dryvist/ansible-proxmox-apps/commit/cd07d45436955fb63a9cc280c7276561eb549f26))
* **agent-sandbox:** poll the job image profile read past the task timeout ([#2654](https://github.com/dryvist/ansible-proxmox-apps/issues/2654)) ([51fafc9](https://github.com/dryvist/ansible-proxmox-apps/commit/51fafc971a6fca3d8492e15d731d3f0b974fe38c))
* **ci:** avoid force reinstalling all Galaxy collections ([#2650](https://github.com/dryvist/ansible-proxmox-apps/issues/2650)) ([747d6ef](https://github.com/dryvist/ansible-proxmox-apps/commit/747d6ef437fc59d6eaa432ac296d631be72aa29f))
* **cribl:** route vscode datatypes to the vscode index ([#2662](https://github.com/dryvist/ansible-proxmox-apps/issues/2662)) ([d4f486e](https://github.com/dryvist/ansible-proxmox-apps/commit/d4f486efd35166ef82508540eb4c389903ec4edd))
* **cribl:** run the pack sync without privilege escalation ([784a5a0](https://github.com/dryvist/ansible-proxmox-apps/commit/784a5a07ef0b794ece44a3ef126d5a721755f2e1))
* **cribl:** run the pack sync without privilege escalation ([#2646](https://github.com/dryvist/ansible-proxmox-apps/issues/2646)) ([784a5a0](https://github.com/dryvist/ansible-proxmox-apps/commit/784a5a07ef0b794ece44a3ef126d5a721755f2e1))
* **grafana_stack:** evaluate the frozen ETL rule on the summed counter ([#2670](https://github.com/dryvist/ansible-proxmox-apps/issues/2670)) ([a6aa070](https://github.com/dryvist/ansible-proxmox-apps/commit/a6aa0707935ed96f962921b26cec1a3f2edf230a))
* **grafana_stack:** provision the webhook credential in contact point settings ([#2666](https://github.com/dryvist/ansible-proxmox-apps/issues/2666)) ([1d96aac](https://github.com/dryvist/ansible-proxmox-apps/commit/1d96aac0f05cf5306d12dd36b37123a8aa2d985b))
* **grafana_stack:** quote the ZDR rule matchers as raw strings ([096d256](https://github.com/dryvist/ansible-proxmox-apps/commit/096d2561a42b20cf0a7f85224e5d34aaeff8d67f))
* **grafana_stack:** use raw strings for alert rule label matchers ([#2659](https://github.com/dryvist/ansible-proxmox-apps/issues/2659)) ([25d09ab](https://github.com/dryvist/ansible-proxmox-apps/commit/25d09ab505ec802a3ae07f1db2b1041cb31b6dd9))
* **openbao:** fetch the clickhouse secret domain only for its consumer groups ([#2643](https://github.com/dryvist/ansible-proxmox-apps/issues/2643)) ([2ab8e76](https://github.com/dryvist/ansible-proxmox-apps/commit/2ab8e761f219ef16ff6be48c91f7e61b8ce5c6ac))
* **prometheus_pve_exporter:** run the exporter as a numeric user that can read its config ([#2657](https://github.com/dryvist/ansible-proxmox-apps/issues/2657)) ([0b35419](https://github.com/dryvist/ansible-proxmox-apps/commit/0b3541904a1cf7b38428948317d29de8eddbf875))
* **prometheus:** declare the agentgateway scrape job once ([#2656](https://github.com/dryvist/ansible-proxmox-apps/issues/2656)) ([d3323e3](https://github.com/dryvist/ansible-proxmox-apps/commit/d3323e3d19402db251a579622782e34a7cd3c400))

## [5.2.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.1.0...v5.2.0) (2026-10-13)


### Features

* **cribl_stream:** collect the LiteLLM price file as one event per model ([#2630](https://github.com/dryvist/ansible-proxmox-apps/issues/2630)) ([c421b99](https://github.com/dryvist/ansible-proxmox-apps/commit/c421b990849f354ab18f4a34a5c02afdb0a13279))
* **postgres:** add a read-only database connection report ([660c2ff](https://github.com/dryvist/ansible-proxmox-apps/commit/660c2ff54a83e1ea08185efcf503a140791a7d9b))
* **postgres:** restore the DR drill from the on-host dump and report connections ([#2639](https://github.com/dryvist/ansible-proxmox-apps/issues/2639)) ([c648336](https://github.com/dryvist/ansible-proxmox-apps/commit/c64833687e4492a8c090c3654eb70061d5009f70))
* **prometheus:** scrape the Proxmox VE exporter per node ([#2638](https://github.com/dryvist/ansible-proxmox-apps/issues/2638)) ([d6137fd](https://github.com/dryvist/ansible-proxmox-apps/commit/d6137fd82d23a3f41b5c1d0f5a7de2c88fb02208))

## [5.1.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v5.0.0...v5.1.0) (2026-10-13)


### Features

* **agent-sandbox:** mint ci-resolver tokens from its own OpenBao identity ([#2590](https://github.com/dryvist/ansible-proxmox-apps/issues/2590)) ([11c7ca6](https://github.com/dryvist/ansible-proxmox-apps/commit/11c7ca6584a79fd5ed95880c0a52cf83f35ece27))
* **alerting:** reduce Grafana notification noise ([bbc73d8](https://github.com/dryvist/ansible-proxmox-apps/commit/bbc73d823428552a19ae753f14d7d7c23c320195))
* **alerting:** reduce Grafana notification noise ([#2617](https://github.com/dryvist/ansible-proxmox-apps/issues/2617)) ([51abdd4](https://github.com/dryvist/ansible-proxmox-apps/commit/51abdd40551e12993fbd19d31d664eb04ce8d7d2))
* **cribl_stream:** accept and route Nautobot drift events ([#2596](https://github.com/dryvist/ansible-proxmox-apps/issues/2596)) ([801936a](https://github.com/dryvist/ansible-proxmox-apps/commit/801936ae339dce1481af4f18ba93d6d7478aa50a))
* **cribl_stream:** join PVE guest name, node and type onto Proxmox metrics ([#2587](https://github.com/dryvist/ansible-proxmox-apps/issues/2587)) ([8cff18a](https://github.com/dryvist/ansible-proxmox-apps/commit/8cff18ab9bebf80da28f3396e4d6c535455aac74))
* **grafana_stack:** alert on ClickHouse part backlog and rejected inserts ([#2624](https://github.com/dryvist/ansible-proxmox-apps/issues/2624)) ([f47d924](https://github.com/dryvist/ansible-proxmox-apps/commit/f47d9249270b88f4ec5ab515f998cc083a8eeec3))
* **grafana:** provision a JSON datasource for LiteLLM model prices ([d14de3e](https://github.com/dryvist/ansible-proxmox-apps/commit/d14de3e6c680bbeb43811a14841f11ba05ae52a7))
* **grafana:** provision a JSON datasource for LiteLLM model prices ([#2625](https://github.com/dryvist/ansible-proxmox-apps/issues/2625)) ([77c8e8d](https://github.com/dryvist/ansible-proxmox-apps/commit/77c8e8d8ca22385d8abd99569f0d25eccbf67640))
* **nautobot:** run the nautobot collection flows from playbooks ([#2623](https://github.com/dryvist/ansible-proxmox-apps/issues/2623)) ([4c3653c](https://github.com/dryvist/ansible-proxmox-apps/commit/4c3653cfafdac6716c55e6248a250aecf234b002))
* **openbao:** select per-engine component tags in the openbao play ([5dd4ead](https://github.com/dryvist/ansible-proxmox-apps/commit/5dd4ead110220b7d192e53a77ddabfb612da060d))
* **openbao:** select per-engine component tags in the openbao play ([#2616](https://github.com/dryvist/ansible-proxmox-apps/issues/2616)) ([2d25e39](https://github.com/dryvist/ansible-proxmox-apps/commit/2d25e39cc82a442022419347a29d0ed7336d9427))
* **prometheus_stack:** scrape the ClickHouse built-in metrics endpoint ([76d83d8](https://github.com/dryvist/ansible-proxmox-apps/commit/76d83d8eb666872e24ff0f7b5966118884806ccd))
* **prometheus_stack:** scrape the ClickHouse built-in metrics endpoint ([#2614](https://github.com/dryvist/ansible-proxmox-apps/issues/2614)) ([b56f925](https://github.com/dryvist/ansible-proxmox-apps/commit/b56f925a6939301ac552dfede251bce13a2d5b02))
* **vikunja:** enable AI Jobs token publishing ([7178447](https://github.com/dryvist/ansible-proxmox-apps/commit/7178447c9e76a0814239c9757c377e10f0022c34))
* **vikunja:** set vikunja_ai_jobs_publish_openbao for the deployment ([#2604](https://github.com/dryvist/ansible-proxmox-apps/issues/2604)) ([c8d886f](https://github.com/dryvist/ansible-proxmox-apps/commit/c8d886f6f03f54047f97b1d5cba716f02119eab2))


### Bug Fixes

* **alerting:** gate Grafana ntfy cutover ([bfb50df](https://github.com/dryvist/ansible-proxmox-apps/commit/bfb50dfb9bfa411cc44fc57385d5fd954c572cde))
* **alerting:** include canaries in evidence search ([f7030fe](https://github.com/dryvist/ansible-proxmox-apps/commit/f7030fea0854713f6cab3d558f0d19cdbe13c747))
* **apt_cacher_ng:** pass through Debian HTTPS mirror and opentofu_cli repo hosts ([#2592](https://github.com/dryvist/ansible-proxmox-apps/issues/2592)) ([5fe5954](https://github.com/dryvist/ansible-proxmox-apps/commit/5fe5954932af8646b709f647347187f27cb1b70a))
* **apt_cacher_ng:** pass through the Debian HTTPS mirror and the opentofu_cli repo hosts ([7b7b409](https://github.com/dryvist/ansible-proxmox-apps/commit/7b7b409f99ccab6a5e93c0ecd5b7fb81cd5ab5e1))
* **apt_cacher_ng:** pass through the opentofu_cli repo redirect target ([#2593](https://github.com/dryvist/ansible-proxmox-apps/issues/2593)) ([599c0c7](https://github.com/dryvist/ansible-proxmox-apps/commit/599c0c7064ffb6e73ae0d9e66b49aee5d318e6ec))
* **cribl_stream:** derive the alert publish URL in role vars ([41d2d5a](https://github.com/dryvist/ansible-proxmox-apps/commit/41d2d5a6aa2aec4e60edcf1b3f598c549f418b1e))
* **cribl_stream:** publish PVE metric identity fields as dimensions ([#2602](https://github.com/dryvist/ansible-proxmox-apps/issues/2602)) ([1182770](https://github.com/dryvist/ansible-proxmox-apps/commit/11827701ea32375193e1abe3068a93d2a41dd804))
* **cribl_stream:** read the installed version in check mode ([#2603](https://github.com/dryvist/ansible-proxmox-apps/issues/2603)) ([e69cc50](https://github.com/dryvist/ansible-proxmox-apps/commit/e69cc50edd71886959ccfaf06432c096f7aaedf8))
* **cribl_stream:** render Grafana alerts as readable Slack text ([#2597](https://github.com/dryvist/ansible-proxmox-apps/issues/2597)) ([30c2f06](https://github.com/dryvist/ansible-proxmox-apps/commit/30c2f0612fb70f0bedb114873ed6e0bfb854eb4c))
* **cribl_stream:** split alert render checks and tighten alert output drift ([302979c](https://github.com/dryvist/ansible-proxmox-apps/commit/302979c073359a00d09dd5d59e2281e0f251dda0))
* **docker_vms:** apply restart policy to systemd-resolved ([5d39de1](https://github.com/dryvist/ansible-proxmox-apps/commit/5d39de185e88dbc2abe9a507f62587938cbd0d87))
* **docker_vms:** apply restart policy to systemd-resolved ([#2586](https://github.com/dryvist/ansible-proxmox-apps/issues/2586)) ([efe8d14](https://github.com/dryvist/ansible-proxmox-apps/commit/efe8d14bec2141f9a89cd31e21ab5a0fac490b41))
* **github_runner:** start runner units when a dependency start failed ([#2599](https://github.com/dryvist/ansible-proxmox-apps/issues/2599)) ([bf5a7ef](https://github.com/dryvist/ansible-proxmox-apps/commit/bf5a7ef02321e0426ecc52047e04c106ea9d79c7))
* **homarr:** pin v2.4.1, whose Debian build links sqlite against glibc ([cc798c5](https://github.com/dryvist/ansible-proxmox-apps/commit/cc798c5529759ddc8366ba99195fad14d87bb2f0))
* **homarr:** print port-wait diagnostics and pin v2.4.1 ([#2626](https://github.com/dryvist/ansible-proxmox-apps/issues/2626)) ([e806199](https://github.com/dryvist/ansible-proxmox-apps/commit/e806199087a2dc6815d99a94228ce6491fed59e1))
* **homarr:** print the unit state and journal when the port never opens ([8b52873](https://github.com/dryvist/ansible-proxmox-apps/commit/8b528731eace2c968d381ed4431cc2b812623193))
* **inventory:** run the live placement read in check mode ([#2598](https://github.com/dryvist/ansible-proxmox-apps/issues/2598)) ([2f2b808](https://github.com/dryvist/ansible-proxmox-apps/commit/2f2b808fd9976e65fc7664e73ca6790384e6344d))
* **nautobot:** group the Nautobot inventory by tag names ([#2607](https://github.com/dryvist/ansible-proxmox-apps/issues/2607)) ([2f4a3b1](https://github.com/dryvist/ansible-proxmox-apps/commit/2f4a3b1986114979ff1bad8b0807772c5a34bda6))
* **site:** load the extra GitHub installation lists from the env document ([83b432a](https://github.com/dryvist/ansible-proxmox-apps/commit/83b432a2e8d5b4926252fd4e81a1c2048aa9ad95))
* **site:** load the extra GitHub installation lists from the env document ([#2613](https://github.com/dryvist/ansible-proxmox-apps/issues/2613)) ([0e973f8](https://github.com/dryvist/ansible-proxmox-apps/commit/0e973f82ddeb448c90e7bfc88b220dfd38bae234))
* **site:** read the env document in check mode ([#2600](https://github.com/dryvist/ansible-proxmox-apps/issues/2600)) ([42fad5a](https://github.com/dryvist/ansible-proxmox-apps/commit/42fad5a52c4127ad0c49bbf5abcce6fa5c4a44d4))
* **ssh_ca_trust:** run the NTP synchronization wait in check mode ([4dddf51](https://github.com/dryvist/ansible-proxmox-apps/commit/4dddf51e98de5d6d0f29deee1d452305693bf284))
* **ssh_ca_trust:** run the NTP synchronization wait in check mode ([#2612](https://github.com/dryvist/ansible-proxmox-apps/issues/2612)) ([6557045](https://github.com/dryvist/ansible-proxmox-apps/commit/65570450355fbb02acb4d337b86177f9a02b3634))

## [5.0.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.59.0...v5.0.0) (2026-10-11)


### ⚠ BREAKING CHANGES

* **openbao:** drop the github-write repository allowlist ([#2528](https://github.com/dryvist/ansible-proxmox-apps/issues/2528))

### Features

* **agent_sandbox:** host dispatcher with terminal sessions and a login check ([4ef824a](https://github.com/dryvist/ansible-proxmox-apps/commit/4ef824aa9b24676b02b6fb9fbe4e69b6bbb86e5e))
* **agent_sandbox:** install the pinned host dispatcher with terminal sessions ([1870757](https://github.com/dryvist/ansible-proxmox-apps/commit/1870757ad5496e19d101a6f03c3a2276ba208b80))
* **agent_sandbox:** pin the dispatcher release and add an hourly login check ([30998c0](https://github.com/dryvist/ansible-proxmox-apps/commit/30998c0554cfe245c8126242c82948b992eda947))
* **agent-sandbox:** deploy the CI resolver service ([#2576](https://github.com/dryvist/ansible-proxmox-apps/issues/2576)) ([c8ed2bd](https://github.com/dryvist/ansible-proxmox-apps/commit/c8ed2bda6152729acd7bada503b481b5433d2d29))
* **ntfy_docker:** spool ntfy-zammad messages Zammad could not take ([#2522](https://github.com/dryvist/ansible-proxmox-apps/issues/2522)) ([5c25fc5](https://github.com/dryvist/ansible-proxmox-apps/commit/5c25fc51cc12666bd141a5a0c58f4aceb424f9dc))
* **ntfy_docker:** turn on the ai-jobs publisher for the ntfy hosts ([#2525](https://github.com/dryvist/ansible-proxmox-apps/issues/2525)) ([1804887](https://github.com/dryvist/ansible-proxmox-apps/commit/18048877a81dbcb7e4cd16537ccf29d5acb3b873))
* **openbao:** add the docs router snapshot key, set and OIDC role ([#2505](https://github.com/dryvist/ansible-proxmox-apps/issues/2505)) ([b55f9b3](https://github.com/dryvist/ansible-proxmox-apps/commit/b55f9b34145e86ae4af700894123908e1a4c4ebd))
* **openbao:** drop the github-write repository allowlist ([#2528](https://github.com/dryvist/ansible-proxmox-apps/issues/2528)) ([e5f1d84](https://github.com/dryvist/ansible-proxmox-apps/commit/e5f1d84b8866274fcf84bf3e8d8a2f56f92157c7))
* **openbao:** split github-work into read and write identities ([#2523](https://github.com/dryvist/ansible-proxmox-apps/issues/2523)) ([fb1ef1d](https://github.com/dryvist/ansible-proxmox-apps/commit/fb1ef1df3045bc39d93ccf765df3348b70085453))


### Bug Fixes

* **agent-sandbox:** make the ZCode Web service optional per host ([#2579](https://github.com/dryvist/ansible-proxmox-apps/issues/2579)) ([70ae4fd](https://github.com/dryvist/ansible-proxmox-apps/commit/70ae4fd7f07652c5824f7c20ef6a11df234dcccb))
* **agent-sandbox:** stop controller-delegated tasks from escalating ([#2580](https://github.com/dryvist/ansible-proxmox-apps/issues/2580)) ([d77f8a9](https://github.com/dryvist/ansible-proxmox-apps/commit/d77f8a917111baf9bc77ea558fb5c2c1fee0f496))
* **apt-cache:** pass through the GitHub release asset hosts ([#2581](https://github.com/dryvist/ansible-proxmox-apps/issues/2581)) ([e087372](https://github.com/dryvist/ansible-proxmox-apps/commit/e0873726eae349cce4d68f74c6d595dc786dc56b))
* **cribl_stream:** take openbao audit `_time` from the record ([#2516](https://github.com/dryvist/ansible-proxmox-apps/issues/2516)) ([e67c38f](https://github.com/dryvist/ansible-proxmox-apps/commit/e67c38fde0e0ebe9f9734bebb1258f2d01853550))
* **github-runner:** apply runner ownership to diagnostics dirs recursively ([#2511](https://github.com/dryvist/ansible-proxmox-apps/issues/2511)) ([0fe98cd](https://github.com/dryvist/ansible-proxmox-apps/commit/0fe98cd982b1eec855e12b0fa33ffc184adcd1e7))
* **nautobot:** defer drives to discovered nodes and honour quantity ([#2573](https://github.com/dryvist/ansible-proxmox-apps/issues/2573)) ([6bf939f](https://github.com/dryvist/ansible-proxmox-apps/commit/6bf939fa6f52fb5796a438eb07bbd0f28ef41cef))
* **openbao:** alert once per rotator failure streak ([#2515](https://github.com/dryvist/ansible-proxmox-apps/issues/2515)) ([f51b466](https://github.com/dryvist/ansible-proxmox-apps/commit/f51b4662c4e3387f6191f3d0a87621caee2a191e))
* **openbao:** compare /32 AppRole binds without the prefix length ([#2526](https://github.com/dryvist/ansible-proxmox-apps/issues/2526)) ([8ab1656](https://github.com/dryvist/ansible-proxmox-apps/commit/8ab16569dae499f8aa4b7da23c70e1c0ce6a88bf))
* **openbao:** give open-llm the rotated-domain secret_id ttl ([#2518](https://github.com/dryvist/ansible-proxmox-apps/issues/2518)) ([6e8bf60](https://github.com/dryvist/ansible-proxmox-apps/commit/6e8bf60bb59dcabdbe7a2809e3b6cb4217cc91b5))
* **openbao:** non-expiring class-bound secret_ids for standing identities ([#2509](https://github.com/dryvist/ansible-proxmox-apps/issues/2509)) ([0b0c711](https://github.com/dryvist/ansible-proxmox-apps/commit/0b0c71163570866a8126d2902a01470567de09b9))
* **openbao:** persist the audit imfile read offset ([#2521](https://github.com/dryvist/ansible-proxmox-apps/issues/2521)) ([3ef0f68](https://github.com/dryvist/ansible-proxmox-apps/commit/3ef0f68864c2724dd5f4bb7d175139f76616e0f1))
* **openbao:** refuse to render the voter-health env file without a HEC token ([#2531](https://github.com/dryvist/ansible-proxmox-apps/issues/2531)) ([9d0dade](https://github.com/dryvist/ansible-proxmox-apps/commit/9d0dade2b0cdcd89e84a55ed92979bd8c3ac7f01))
* **openbao:** restart notified voters one at a time ([#2519](https://github.com/dryvist/ansible-proxmox-apps/issues/2519)) ([213209b](https://github.com/dryvist/ansible-proxmox-apps/commit/213209b3e6d27a3e2157992ed8e4045a3aa083ed))
* **openbao:** scheduled AppRole rotation renews itself first and survives a failed domain ([#2510](https://github.com/dryvist/ansible-proxmox-apps/issues/2510)) ([9acd47a](https://github.com/dryvist/ansible-proxmox-apps/commit/9acd47a2f528cdcbc44024a770aab31d38d10e96))
* **openbao:** tag and order the per-App GitHub mount phase ([#2514](https://github.com/dryvist/ansible-proxmox-apps/issues/2514)) ([f6820e5](https://github.com/dryvist/ansible-proxmox-apps/commit/f6820e52b56be5a81262d31f2e2a6789ef4768ae))
* **openbao:** unlimited secret_id uses for local-llm, hermes and ai-donna ([#2524](https://github.com/dryvist/ansible-proxmox-apps/issues/2524)) ([4064b68](https://github.com/dryvist/ansible-proxmox-apps/commit/4064b68b7a66ff3106f2b2ade7c13c3c536f2684))
* **pre-commit:** report when the ansible-lint lock tools are missing ([#2538](https://github.com/dryvist/ansible-proxmox-apps/issues/2538)) ([c1c1471](https://github.com/dryvist/ansible-proxmox-apps/commit/c1c14716e1cdd8e8c40f236076ceffb98c4e119c))
* **run-ansible:** count only host rows in the play recap guard ([#2566](https://github.com/dryvist/ansible-proxmox-apps/issues/2566)) ([9d89840](https://github.com/dryvist/ansible-proxmox-apps/commit/9d89840ef94e61a74cc664d7ffe13bee90bd2140))
* **status_stack:** correct cribl, hindsight and guest ICMP probe targets ([#2517](https://github.com/dryvist/ansible-proxmox-apps/issues/2517)) ([f086305](https://github.com/dryvist/ansible-proxmox-apps/commit/f086305b174e8b935842f37f5e5788e69f01f3df))


### Performance

* **pre-commit:** lint only staged files with ansible-lint ([#2527](https://github.com/dryvist/ansible-proxmox-apps/issues/2527)) ([5e342ec](https://github.com/dryvist/ansible-proxmox-apps/commit/5e342ecfd2ea781d614695e859b1171fb9b1868c))

## [4.59.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.58.0...v4.59.0) (2026-10-09)


### Features

* add GitHub agent flow identities ([b3bd626](https://github.com/dryvist/ansible-proxmox-apps/commit/b3bd6260643c4952f6bfbb8578b81e62969cf3d2))
* add GitHub agent flow identities ([2394ec1](https://github.com/dryvist/ansible-proxmox-apps/commit/2394ec13b3752d3909f8a3711180af15feb19303))
* **cribl:** map Stage 0 metadata to Langfuse ([0055636](https://github.com/dryvist/ansible-proxmox-apps/commit/0055636c50968a7e699a14aec60815340a191632))
* **cribl:** map Stage 0 metadata to Langfuse ([cc816de](https://github.com/dryvist/ansible-proxmox-apps/commit/cc816de5eebf8d0261d1e1126bd3703f07d70c95))
* **cribl:** project consumer trace fields into native sink attributes ([#2467](https://github.com/dryvist/ansible-proxmox-apps/issues/2467)) ([ef5c7ca](https://github.com/dryvist/ansible-proxmox-apps/commit/ef5c7ca9ddcefe891fcac6c3d417e34e5261ea28))
* **ntfy:** add informational topics with their own Slack channel ([#2491](https://github.com/dryvist/ansible-proxmox-apps/issues/2491)) ([595d818](https://github.com/dryvist/ansible-proxmox-apps/commit/595d8180fc0c3b2cc64757001e497f49e6b8284f))
* **openbao:** add github-work App mount, policy and AppRole ([5eb0048](https://github.com/dryvist/ansible-proxmox-apps/commit/5eb0048b93d73b35a2a7f694a9e13a5aeb5308cc))
* **openbao:** add github-work App mount, policy and AppRole ([1029bb1](https://github.com/dryvist/ansible-proxmox-apps/commit/1029bb1cbd9aba83bba4be0cd8a1c33c5f31c629))


### Bug Fixes

* assert the single benchmark router key ([#2479](https://github.com/dryvist/ansible-proxmox-apps/issues/2479)) ([af491b9](https://github.com/dryvist/ansible-proxmox-apps/commit/af491b9c4800ae407676ecf47b789ac94a1fa9c7))
* **ci:** add Molecule scenario for ntfy_docker ([1d98f7d](https://github.com/dryvist/ansible-proxmox-apps/commit/1d98f7db5d46a81522bfc3fb41ddc4786b969f1a))
* **ci:** add Molecule scenario for ntfy_docker ([9264e40](https://github.com/dryvist/ansible-proxmox-apps/commit/9264e40cba5890e59711f6d69cefed2514f560bf))
* **ci:** discover the full scenario matrix on main pushes ([#2484](https://github.com/dryvist/ansible-proxmox-apps/issues/2484)) ([4ffb1e9](https://github.com/dryvist/ansible-proxmox-apps/commit/4ffb1e9eaebc60b810895859532464b1985ae179))
* **ci:** grant actions: read to daily run limit callers ([#2495](https://github.com/dryvist/ansible-proxmox-apps/issues/2495)) ([fae0ce8](https://github.com/dryvist/ansible-proxmox-apps/commit/fae0ce81837f3a3ca2fc99e4bc142d50d82b9726))
* **ci:** require full Molecule coverage for main PRs ([df16f66](https://github.com/dryvist/ansible-proxmox-apps/commit/df16f66cd0540c932380320325acfe4f1cab9277))
* **ci:** require full Molecule coverage for main PRs ([0d81963](https://github.com/dryvist/ansible-proxmox-apps/commit/0d8196310e82271c5cd769968797164150c74d45))
* **ci:** run ntfy_docker scenario's nested Docker on vfs ([feaca52](https://github.com/dryvist/ansible-proxmox-apps/commit/feaca52a689119615cfe36cfc3c06bb3298dac87))
* generate router keys through shared catalog ([#2474](https://github.com/dryvist/ansible-proxmox-apps/issues/2474)) ([7bc0aad](https://github.com/dryvist/ansible-proxmox-apps/commit/7bc0aad95e080790c1a99c07af60f15466a71c67))
* **github-runner:** align inventory access with container user ([#2477](https://github.com/dryvist/ansible-proxmox-apps/issues/2477)) ([fc90db1](https://github.com/dryvist/ansible-proxmox-apps/commit/fc90db1abb58efe83b1e4fa6cc5dfacd71d32e70))
* **inventory:** preserve tag-selected secret coverage ([17c22b0](https://github.com/dryvist/ansible-proxmox-apps/commit/17c22b0cf94f327f3f1d1d1f9a5b6fb2a8c44e0b))
* load shared role defaults from directory ([bd1b946](https://github.com/dryvist/ansible-proxmox-apps/commit/bd1b946649f3f8095b694520bd344d5062724ae9))
* **ntfy:** log the Zammad relay exception with traceback and request URL ([#2487](https://github.com/dryvist/ansible-proxmox-apps/issues/2487)) ([94ad480](https://github.com/dryvist/ansible-proxmox-apps/commit/94ad48070779f39a117170e1e9ee7eaaaedc0ae1))
* **ntfy:** single-quote the Zammad topic-group JSON in the subscriber env file ([#2486](https://github.com/dryvist/ansible-proxmox-apps/issues/2486)) ([d566793](https://github.com/dryvist/ansible-proxmox-apps/commit/d5667935a5b28250b82704d76aa4b1bf2f39a20f))
* **ntfy:** sort Zammad topics so the CLI client config is idempotent ([86ea675](https://github.com/dryvist/ansible-proxmox-apps/commit/86ea6758c82da63b47b3315500e2bdf78df6d576))
* **openbao_secrets:** take the issuer path only where flow-lock runs ([#2503](https://github.com/dryvist/ansible-proxmox-apps/issues/2503)) ([4c73731](https://github.com/dryvist/ansible-proxmox-apps/commit/4c73731ddb9b51fceff8ab7f4060ca0e54cae00f))
* **openbao:** rotate the ai-donna AppRole secret_id with the other agent identities ([#2465](https://github.com/dryvist/ansible-proxmox-apps/issues/2465)) ([9eb8c55](https://github.com/dryvist/ansible-proxmox-apps/commit/9eb8c554fd1054be8760c5da21560ad592f2228f))
* **openbao:** run init store calls on the CLI host ([b09dc08](https://github.com/dryvist/ansible-proxmox-apps/commit/b09dc08ab6483f4a15479fb03ae7cdfdeb88d4e2))
* **openbao:** run init store calls on the CLI host ([204a835](https://github.com/dryvist/ansible-proxmox-apps/commit/204a835ab0afdfe4687d9dd8f4d8de543d5af804))
* **runners:** consume published APT cache endpoint ([#2472](https://github.com/dryvist/ansible-proxmox-apps/issues/2472)) ([fcba6b8](https://github.com/dryvist/ansible-proxmox-apps/commit/fcba6b841c007854d90507ec9ece7b96ec4e0f0a))
* scope Molecule CI to mapped coverage ([8e2157a](https://github.com/dryvist/ansible-proxmox-apps/commit/8e2157a8456d2923bcae5cc96a8c93951663c900))
* scope Molecule CI to mapped coverage ([0570914](https://github.com/dryvist/ansible-proxmox-apps/commit/05709143593aa2249bc0e1a455731a1b1ec5e71f))
* **tests:** load cribl edge defaults directory ([d95021d](https://github.com/dryvist/ansible-proxmox-apps/commit/d95021d8d265fdf0ca9d72d621bf6833c7109bc8))

## [4.58.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.57.1...v4.58.0) (2026-10-07)


### Features

* **agent-sandbox:** route CLI event logs over S2S ([#2420](https://github.com/dryvist/ansible-proxmox-apps/issues/2420)) ([dffa533](https://github.com/dryvist/ansible-proxmox-apps/commit/dffa5338f49590e47e29c0941f9ab1fcb978aeb1))
* **config:** add exact path entries ([64c0199](https://github.com/dryvist/ansible-proxmox-apps/commit/64c019966eca197c2aa9b4b047ec83a120544a45))
* **config:** add exact path entries ([d92137f](https://github.com/dryvist/ansible-proxmox-apps/commit/d92137f64cd478c93f96488d9cad533362222a1f))
* **glance:** add opt-in LLM profile custom-api widget ([#2423](https://github.com/dryvist/ansible-proxmox-apps/issues/2423)) ([7e9b5a1](https://github.com/dryvist/ansible-proxmox-apps/commit/7e9b5a156de479b2f701d3beaa36ebe865c9cffe))
* **glance:** enable the deployment-profile tile with a generated router key ([#2449](https://github.com/dryvist/ansible-proxmox-apps/issues/2449)) ([67a996a](https://github.com/dryvist/ansible-proxmox-apps/commit/67a996a8cc014ac6d63636fe0a4daa15c0dab3cf))
* **grafana:** add OpenBao and workstation alert rules ([#2445](https://github.com/dryvist/ansible-proxmox-apps/issues/2445)) ([b9eb1ab](https://github.com/dryvist/ansible-proxmox-apps/commit/b9eb1ab256b685127e98d3eb9ac68ab7d6f3411d))
* **metrics:** fan out Cribl GPU metrics to Prometheus ([#2435](https://github.com/dryvist/ansible-proxmox-apps/issues/2435)) ([a33dd7d](https://github.com/dryvist/ansible-proxmox-apps/commit/a33dd7d22e3aa804cc97bf8b842cfcd4e8c67960))
* **nautobot:** add procurement CustomFields to the hardware seed job ([ef194a2](https://github.com/dryvist/ansible-proxmox-apps/commit/ef194a2b2ddd8ea3288438aad541dcd0811cb333))
* **openbao:** add bounded admin session role ([9642c71](https://github.com/dryvist/ansible-proxmox-apps/commit/9642c7170236a46b20c68edcf1ace1b82f9dda3e))
* **openbao:** grant read-only Splunk MCP access ([bda93ea](https://github.com/dryvist/ansible-proxmox-apps/commit/bda93eaf0975746ef478ee3237e4a8fbc7f8ed24))
* **openbao:** grant read-only Splunk MCP access ([7759a44](https://github.com/dryvist/ansible-proxmox-apps/commit/7759a44034e755d40c792e60d5d98b729c3f72de))
* **openbao:** use per-call AppRole credentials ([#2437](https://github.com/dryvist/ansible-proxmox-apps/issues/2437)) ([60df363](https://github.com/dryvist/ansible-proxmox-apps/commit/60df363bd6ca9f19665fbfd0dc1a7606d9a56653))
* **prometheus:** scrape cadvisor and keep guest disk metrics ([#2454](https://github.com/dryvist/ansible-proxmox-apps/issues/2454)) ([8e602c2](https://github.com/dryvist/ansible-proxmox-apps/commit/8e602c24386b088e7322a00e4eab58aba9584c3a))


### Bug Fixes

* **agent_sandbox:** gate dispatcher alert validation ([#2405](https://github.com/dryvist/ansible-proxmox-apps/issues/2405)) ([df7d9f9](https://github.com/dryvist/ansible-proxmox-apps/commit/df7d9f9636f5a8e31b1268beff9ca4375f4d9ca2))
* **agent_sandbox:** read keyed getent group fields ([#2407](https://github.com/dryvist/ansible-proxmox-apps/issues/2407)) ([2dda38e](https://github.com/dryvist/ansible-proxmox-apps/commit/2dda38e97786b850a1005f0ee55cfc63fd5328dc))
* **agent-sandbox:** allow ZCode config download ([#2444](https://github.com/dryvist/ansible-proxmox-apps/issues/2444)) ([bc634b2](https://github.com/dryvist/ansible-proxmox-apps/commit/bc634b2dafcd14c4e772b16c8a65a8d50f63c975))
* **alerting:** route notifications through Cribl ([#2417](https://github.com/dryvist/ansible-proxmox-apps/issues/2417)) ([f1595d9](https://github.com/dryvist/ansible-proxmox-apps/commit/f1595d91f9fd67760a9e9fb405c797445fe35358))
* **ansible-lint:** exclude local direnv ([#2412](https://github.com/dryvist/ansible-proxmox-apps/issues/2412)) ([e483ceb](https://github.com/dryvist/ansible-proxmox-apps/commit/e483ceb0d9de5b06fced63383fc37490c1b6fe80))
* **auth:** parameterize role defaults ([#2443](https://github.com/dryvist/ansible-proxmox-apps/issues/2443)) ([6a0bb93](https://github.com/dryvist/ansible-proxmox-apps/commit/6a0bb9361a963dc9c70227b278234742a1e00f37))
* build router key paths from the consumer catalog ([1f93077](https://github.com/dryvist/ansible-proxmox-apps/commit/1f930773b03da35c402e4e77538af9699dfada0f))
* **cribl:** send S2S spans to trace outputs ([#2426](https://github.com/dryvist/ansible-proxmox-apps/issues/2426)) ([728dc75](https://github.com/dryvist/ansible-proxmox-apps/commit/728dc754f500519c95483e33e43a070a76a36f00))
* **homarr:** configure trusted integration certificates ([#2406](https://github.com/dryvist/ansible-proxmox-apps/issues/2406)) ([8e010f2](https://github.com/dryvist/ansible-proxmox-apps/commit/8e010f25ecb9ba21c822e993f9f3ad6ab2be97ff))
* **inventory:** pin node host keys declared on tofu_data.nodes ([#2453](https://github.com/dryvist/ansible-proxmox-apps/issues/2453)) ([8a3ebba](https://github.com/dryvist/ansible-proxmox-apps/commit/8a3ebba51374f8bd4cd8327433f2e8841d64d2b4))
* **inventory:** propagate facts to force-persistence delegates ([#2460](https://github.com/dryvist/ansible-proxmox-apps/issues/2460)) ([2ad0c92](https://github.com/dryvist/ansible-proxmox-apps/commit/2ad0c92a83e3eebbd9a67a770b77720e4e966f7e))
* **inventory:** scope fact propagation to selected tags ([f3e7790](https://github.com/dryvist/ansible-proxmox-apps/commit/f3e7790b3951c30f96399d6169ea399a9f853721))
* **lint:** exclude environment profile directory ([#2413](https://github.com/dryvist/ansible-proxmox-apps/issues/2413)) ([85e6a58](https://github.com/dryvist/ansible-proxmox-apps/commit/85e6a58ec07dbb71197cebe859261a2bf9c49dd7))
* **lint:** exclude local links ([#2414](https://github.com/dryvist/ansible-proxmox-apps/issues/2414)) ([471aef1](https://github.com/dryvist/ansible-proxmox-apps/commit/471aef1767ee796d4ef4a5fe815f8f5de5a9417e))
* mint flow-lock IDs through approle-issuer ([f7d7b8e](https://github.com/dryvist/ansible-proxmox-apps/commit/f7d7b8e8add0b26b9d5409bc745399781a67bf7a))
* **nautobot:** stub ensure_procurement_fields and add queryset exclude/delete fakes ([680440e](https://github.com/dryvist/ansible-proxmox-apps/commit/680440ea9a324cf7c8c0c11afed920c688240af7))
* **openbao:** do not declare the Hermes policies without an installation ([#2448](https://github.com/dryvist/ansible-proxmox-apps/issues/2448)) ([1827778](https://github.com/dryvist/ansible-proxmox-apps/commit/1827778c17ca21bbfe3a763dce6dea55343e7a7b))
* **openbao:** extend reconcile token session TTL ([0d57ffd](https://github.com/dryvist/ansible-proxmox-apps/commit/0d57ffd1640c895982ba36790f19d30678314add))
* **openbao:** extend reconcile token session TTL ([48c4d19](https://github.com/dryvist/ansible-proxmox-apps/commit/48c4d19be5605421c95152b27d733f77293d935d))
* **openbao:** reconcile through per-call issuer ([#2446](https://github.com/dryvist/ansible-proxmox-apps/issues/2446)) ([beb5e1c](https://github.com/dryvist/ansible-proxmox-apps/commit/beb5e1c4c164ed32d6a00f5c27c099f776ecbb82))
* **openbao:** restore Cribl Mac rotation catalog ([310deac](https://github.com/dryvist/ansible-proxmox-apps/commit/310deace8ef8283fdfc90b1ebd128a2a9ba42abc))
* **openbao:** run the undeclared-live AppRole calls on the CLI host ([#2450](https://github.com/dryvist/ansible-proxmox-apps/issues/2450)) ([2cfd819](https://github.com/dryvist/ansible-proxmox-apps/commit/2cfd81904580692307086d64af1f936b1fa571b5))
* **openbao:** send the app-secret promote write from the CLI host ([#2452](https://github.com/dryvist/ansible-proxmox-apps/issues/2452)) ([5e0ae5e](https://github.com/dryvist/ansible-proxmox-apps/commit/5e0ae5e464b7b228d579bd35a8caf5119c36e75a))
* restore Cribl Mac rotation catalog ([a728d17](https://github.com/dryvist/ansible-proxmox-apps/commit/a728d17bf2993e0feb8e7dc784d349205528c295))
* **run-ansible:** keep known_hosts marker lines out of the pct read path ([#2456](https://github.com/dryvist/ansible-proxmox-apps/issues/2456)) ([6dae886](https://github.com/dryvist/ansible-proxmox-apps/commit/6dae886012f508c74efbeecd6509b9aca5988fb2))
* **run-ansible:** let the reviewed host-key pin win over stale known_hosts lines ([#2459](https://github.com/dryvist/ansible-proxmox-apps/issues/2459)) ([972a4d5](https://github.com/dryvist/ansible-proxmox-apps/commit/972a4d546058455c33df11154fb5370683a48a16))
* **runner:** start runner containers as a non-root user ([#2431](https://github.com/dryvist/ansible-proxmox-apps/issues/2431)) ([32eee6d](https://github.com/dryvist/ansible-proxmox-apps/commit/32eee6d6840c504651cceb39c1dba393a071a098))
* **technitium_dns:** gate the secondary zone include on the secondary role ([9e92c4c](https://github.com/dryvist/ansible-proxmox-apps/commit/9e92c4c48b137973467ceb8607514409f2ad6736))
* **technitium_dns:** recreate a secondary zone whose serial is ahead of the primary ([c94b40b](https://github.com/dryvist/ansible-proxmox-apps/commit/c94b40be1b296422e4e1025d4b530567ac9ad359))
* **technitium_dns:** recreate a secondary zone whose serial is ahead of the primary ([b3f28b8](https://github.com/dryvist/ansible-proxmox-apps/commit/b3f28b844f1d04bfe65cbad5d0c17d5419aa3d65))
* **technitium:** match ingress route host fallback ([#2429](https://github.com/dryvist/ansible-proxmox-apps/issues/2429)) ([547a9e8](https://github.com/dryvist/ansible-proxmox-apps/commit/547a9e81e81bc2cf3e382d7f7485eb4e86dbd0b1))


### Performance

* batch helper deploys and coalesce restarts ([e7cf7e9](https://github.com/dryvist/ansible-proxmox-apps/commit/e7cf7e9950f04bdf1df140e4dc96949c6d1ca939))
* **dashboard:** reuse persistent sessions ([#2424](https://github.com/dryvist/ansible-proxmox-apps/issues/2424)) ([faefc46](https://github.com/dryvist/ansible-proxmox-apps/commit/faefc46112b30066987c77f4dece28f0073d608f))
* **homarr:** batch converger deployment and coalesce restarts ([9425906](https://github.com/dryvist/ansible-proxmox-apps/commit/94259064afe1456145b27192c4b02fa520a79493))

## [4.57.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.57.0...v4.57.1) (2026-10-04)


### Bug Fixes

* align the domain catalog ([9ceae19](https://github.com/dryvist/ansible-proxmox-apps/commit/9ceae19f54d374d515d3161519c37fb72c3b9094))
* bound scheduled rotation catalog ([#2399](https://github.com/dryvist/ansible-proxmox-apps/issues/2399)) ([09db846](https://github.com/dryvist/ansible-proxmox-apps/commit/09db846757ff53374e676eeecd0960824e2718e5))

## [4.57.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.56.0...v4.57.0) (2026-10-04)


### Features

* **agent_sandbox:** provide dispatcher alert settings ([#2382](https://github.com/dryvist/ansible-proxmox-apps/issues/2382)) ([0778f9d](https://github.com/dryvist/ansible-proxmox-apps/commit/0778f9d41e1b4df620d3b3b91029e59751090f5d))
* **grafana_stack:** AI alert rules and dashboards from grafana-dashboards ([#2381](https://github.com/dryvist/ansible-proxmox-apps/issues/2381)) ([de20ea5](https://github.com/dryvist/ansible-proxmox-apps/commit/de20ea5957c2a03baee907831dcc098f7e8514f8))
* **openbao:** add Cribl Edge generated fields and readers ([#2386](https://github.com/dryvist/ansible-proxmox-apps/issues/2386)) ([c047bb3](https://github.com/dryvist/ansible-proxmox-apps/commit/c047bb3026df0fdbc4bc93926a34389ec2d09e63))
* **openbao:** add Hermes configuration ([#2379](https://github.com/dryvist/ansible-proxmox-apps/issues/2379)) ([fff756a](https://github.com/dryvist/ansible-proxmox-apps/commit/fff756a02d755e9ae928caedec5f9094a7745f8d))


### Bug Fixes

* **agent-sandbox:** derive ingress addresses from inventory ([#2378](https://github.com/dryvist/ansible-proxmox-apps/issues/2378)) ([845e910](https://github.com/dryvist/ansible-proxmox-apps/commit/845e9103c003b3197ef76d06ba33e9336e102116))
* **cribl_stream:** report default auth status and rotate if accepted ([#2376](https://github.com/dryvist/ansible-proxmox-apps/issues/2376)) ([2a7ae16](https://github.com/dryvist/ansible-proxmox-apps/commit/2a7ae1658bc8e4a7cdab004851042f96f51aaa82))
* **cribl_stream:** route LLM Prometheus jobs to llm_metrics ([#2380](https://github.com/dryvist/ansible-proxmox-apps/issues/2380)) ([aa0e426](https://github.com/dryvist/ansible-proxmox-apps/commit/aa0e4265d7d92476f35cb081e584e2e9c92c14c1))
* **cribl-stream:** keep OTLP spans out of Splunk ([#2385](https://github.com/dryvist/ansible-proxmox-apps/issues/2385)) ([abf5640](https://github.com/dryvist/ansible-proxmox-apps/commit/abf564069e891cc5affe2bb8ea033d174eb90a36))
* **cribl:** classify LlamaIndex input as syslog ([#2388](https://github.com/dryvist/ansible-proxmox-apps/issues/2388)) ([8816b90](https://github.com/dryvist/ansible-proxmox-apps/commit/8816b90fbb2740decc697065a0f1975b97a22ff2))
* **cribl:** drop OTLP spans before Splunk HEC ([#2391](https://github.com/dryvist/ansible-proxmox-apps/issues/2391)) ([163f1b1](https://github.com/dryvist/ansible-proxmox-apps/commit/163f1b1dc06bf9a4efc08cf23638a19cfa32d82f))
* **homarr:** inspect integration mutation results ([#2387](https://github.com/dryvist/ansible-proxmox-apps/issues/2387)) ([c505650](https://github.com/dryvist/ansible-proxmox-apps/commit/c505650fe4c8ca60a6e52fe1df292dae058713b4))
* source the Web bind from network facts ([#2389](https://github.com/dryvist/ansible-proxmox-apps/issues/2389)) ([7e66b5f](https://github.com/dryvist/ansible-proxmox-apps/commit/7e66b5ffc9ad9042c4e40aa0874e3b78aa3eb20e))

## [4.56.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.55.4...v4.56.0) (2026-10-04)


### Features

* **agent_sandbox:** add opt-in boundary probe ([#2367](https://github.com/dryvist/ansible-proxmox-apps/issues/2367)) ([7437f25](https://github.com/dryvist/ansible-proxmox-apps/commit/7437f255e4b1804a21645b0267310e48438d8263))
* **agent_sandbox:** add persistent ZCode Web service and feeder ([#2365](https://github.com/dryvist/ansible-proxmox-apps/issues/2365)) ([2a34eb0](https://github.com/dryvist/ansible-proxmox-apps/commit/2a34eb08a10d2dee4554334a8657a1b6f6081465))
* **agent-sandbox:** add tagged file refresh ([0bd562f](https://github.com/dryvist/ansible-proxmox-apps/commit/0bd562ff95738e61c94c430af5524b236edad9ae))
* **openbao:** accept a pre-issued rotator token in the rotation play ([#2363](https://github.com/dryvist/ansible-proxmox-apps/issues/2363)) ([c4bde0b](https://github.com/dryvist/ansible-proxmox-apps/commit/c4bde0b7eccdee053f4bd8c8c99f22f38e347d01))
* **openbao:** add agent-ssh-sign AppRole for workstation SSH signing ([#2359](https://github.com/dryvist/ansible-proxmox-apps/issues/2359)) ([8f99324](https://github.com/dryvist/ansible-proxmox-apps/commit/8f9932429d6785a085249c95b3ea98c52ee09e39))
* **openbao:** add local-llm-workstation AppRole for workstation reads ([#2352](https://github.com/dryvist/ansible-proxmox-apps/issues/2352)) ([0a4bf0e](https://github.com/dryvist/ansible-proxmox-apps/commit/0a4bf0e0bbd1f92c85f3d6eb958b334eef2d1c63))
* **openbao:** generate hindsight_api_key in apps/hindsight ([#2354](https://github.com/dryvist/ansible-proxmox-apps/issues/2354)) ([41d5563](https://github.com/dryvist/ansible-proxmox-apps/commit/41d556303fd2f937b5d6eae1983f59c048e7d372))
* **openbao:** grant observability read on the OpenRouter usage key ([#2357](https://github.com/dryvist/ansible-proxmox-apps/issues/2357)) ([6831214](https://github.com/dryvist/ansible-proxmox-apps/commit/683121459c4c80591dbe087f8d8dbcb982c6befc))
* **openbao:** rotate the open-llm secret_id on the scheduled cadence ([#2356](https://github.com/dryvist/ansible-proxmox-apps/issues/2356)) ([5e00cbb](https://github.com/dryvist/ansible-proxmox-apps/commit/5e00cbb99862ab8a52b96ded53f0a425ca59451b))


### Bug Fixes

* **agent_sandbox:** accept any curl failure with a 403 in the deny probe ([29f8bc7](https://github.com/dryvist/ansible-proxmox-apps/commit/29f8bc7b78674623e71d9e64d88a58401909c02b))
* **agent_sandbox:** accept any curl failure with a 403 in the deny probe ([d45cca9](https://github.com/dryvist/ansible-proxmox-apps/commit/d45cca9125c65fe49c435fcb7c65f0d34b3a7b36))
* **agent_sandbox:** create the sandbox directory before the nftables ruleset ([09e703f](https://github.com/dryvist/ansible-proxmox-apps/commit/09e703f5c004adf7c44bfcddd70aabf87222df09))
* **agent_sandbox:** create the sandbox directory before the nftables ruleset ([6898d64](https://github.com/dryvist/ansible-proxmox-apps/commit/6898d64e2b42bc22a06f4778505fdb6380fb72a0))
* **agent_sandbox:** match tab-indented rules in the nft drop assertion ([073a1fc](https://github.com/dryvist/ansible-proxmox-apps/commit/073a1fcbd80a986ea31ce10a20d6095c30385af5))
* **agent_sandbox:** match tab-indented rules in the nft drop assertion ([7aa67e1](https://github.com/dryvist/ansible-proxmox-apps/commit/7aa67e19fee2bb399a3ab686e7fe8ee77f366fb0))
* **homarr:** recover dpkg state before install ([#2368](https://github.com/dryvist/ansible-proxmox-apps/issues/2368)) ([5718aac](https://github.com/dryvist/ansible-proxmox-apps/commit/5718aacea9ace89187ca335294933940339ffce2))
* **inventory:** validate role host selection ([#2347](https://github.com/dryvist/ansible-proxmox-apps/issues/2347)) ([78412fe](https://github.com/dryvist/ansible-proxmox-apps/commit/78412fedf2c2e280a1e5a7221a90111f8d6603c2))
* **ntfy:** allow server-only integration scope ([23e9930](https://github.com/dryvist/ansible-proxmox-apps/commit/23e993055af2772e278822881f5a72b4f69cb299))
* **ntfy:** bound replay cache duration ([#2364](https://github.com/dryvist/ansible-proxmox-apps/issues/2364)) ([29c76a8](https://github.com/dryvist/ansible-proxmox-apps/commit/29c76a839b4b8837440954d2d567dcdb13411073))
* **openbao:** mask the role_id read in domain rotation ([#2371](https://github.com/dryvist/ansible-proxmox-apps/issues/2371)) ([566096a](https://github.com/dryvist/ansible-proxmox-apps/commit/566096ae1e7bd5692b7fac12ee57a5710633658c))
* **openbao:** parse the live AppRole list as a bare array ([#2351](https://github.com/dryvist/ansible-proxmox-apps/issues/2351)) ([89d37fa](https://github.com/dryvist/ansible-proxmox-apps/commit/89d37fa507251b3d39ddc78a8b2c0abac2205dae))
* **openbao:** write KV secret values through the API, never argv ([#2370](https://github.com/dryvist/ansible-proxmox-apps/issues/2370)) ([67736f2](https://github.com/dryvist/ansible-proxmox-apps/commit/67736f224affbf46bc880d1399eac1901755dfb1))
* **service_deadman:** name the runbook in every ntfy alert ([4fbd29e](https://github.com/dryvist/ansible-proxmox-apps/commit/4fbd29e7401df89e5b85e5e652f27ab2f667aaa0))
* **service_deadman:** name the runbook in every ntfy alert ([9d58f18](https://github.com/dryvist/ansible-proxmox-apps/commit/9d58f180ddbb2d138137f47f261352071aee57d2))
* **traefik:** publish dashboard credentials from one host per run ([914d831](https://github.com/dryvist/ansible-proxmox-apps/commit/914d831bedcc4b14e0a17597e73609c25e2548cf))
* **traefik:** run the dashboard publish task on one host per play ([ad31d43](https://github.com/dryvist/ansible-proxmox-apps/commit/ad31d43d32232ec877d2768e1945f1b8afe0debc))

## [4.55.4](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.55.3...v4.55.4) (2026-10-04)


### Bug Fixes

* **openbao:** load the scheduled identity's name from 05g in the rotation play ([046c728](https://github.com/dryvist/ansible-proxmox-apps/commit/046c728f287ac815e14f2ddf2dce17a6cdc11c1f))
* **openbao:** load the scheduled identity's name from 05g in the rotation play ([66941fc](https://github.com/dryvist/ansible-proxmox-apps/commit/66941fcb84c65324dfd504a79f0b303119d1998e))

## [4.55.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.55.2...v4.55.3) (2026-10-03)


### Bug Fixes

* **cribl_stream:** mask credentials on every route with a role-owned pipeline ([#2317](https://github.com/dryvist/ansible-proxmox-apps/issues/2317)) ([c4fea1e](https://github.com/dryvist/ansible-proxmox-apps/commit/c4fea1ef7281149cfb0f5c3230d9fb0cc98e1d51))

## [4.55.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.55.1...v4.55.2) (2026-10-03)


### Bug Fixes

* **ntfy_docker:** ntfy-zammad sets customer_id on ticket create ([#2308](https://github.com/dryvist/ansible-proxmox-apps/issues/2308)) ([38a9996](https://github.com/dryvist/ansible-proxmox-apps/commit/38a999616b11fa81298147a4bf8e3c81e0e910ae))
* **unpoller:** config file header is a static comment ([#2312](https://github.com/dryvist/ansible-proxmox-apps/issues/2312)) ([90eceef](https://github.com/dryvist/ansible-proxmox-apps/commit/90eceef808cdaa81e26c2d78ee21dd8f00b5a721))
* **unpoller:** drop namespace sandboxing inside a container; check the listener ([#2309](https://github.com/dryvist/ansible-proxmox-apps/issues/2309)) ([7106d82](https://github.com/dryvist/ansible-proxmox-apps/commit/7106d82242384572f4e08c2a506c558a1768ebeb))
* **unpoller:** start with a minimal config file ([#2310](https://github.com/dryvist/ansible-proxmox-apps/issues/2310)) ([79f8789](https://github.com/dryvist/ansible-proxmox-apps/commit/79f8789a6475b53b3a0a10ae627a7ff4e5fdf544))

## [4.55.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.55.0...v4.55.1) (2026-10-03)


### Bug Fixes

* **cribl_stream:** set the in_unpoller logLevel the prometheus source requires ([#2304](https://github.com/dryvist/ansible-proxmox-apps/issues/2304)) ([a9b1f01](https://github.com/dryvist/ansible-proxmox-apps/commit/a9b1f0158899dddfdd7d21388550db4a9aa7f97a))
* **ntfy:** accept both Zammad ticket-search response shapes ([#2299](https://github.com/dryvist/ansible-proxmox-apps/issues/2299)) ([1d559ac](https://github.com/dryvist/ansible-proxmox-apps/commit/1d559ac69ffa26237509dc3f54774cb150994db8))
* **openbao_secrets:** decide a failed AppRole login without failing the task ([#2301](https://github.com/dryvist/ansible-proxmox-apps/issues/2301)) ([77dc9fa](https://github.com/dryvist/ansible-proxmox-apps/commit/77dc9fa3cf7e89f29c25fbcd3602e81326a58d89))

## [4.55.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.54.0...v4.55.0) (2026-10-03)


### Features

* **cribl_stream:** republish Mac llm_metrics as native metrics ([#2283](https://github.com/dryvist/ansible-proxmox-apps/issues/2283)) ([e5717b9](https://github.com/dryvist/ansible-proxmox-apps/commit/e5717b9dc6b5393e8f48709f0ce8bc161f45a9ae))
* **ntfy:** add an end-to-end canary to the off-site deadman ([#2285](https://github.com/dryvist/ansible-proxmox-apps/issues/2285)) ([b38aefa](https://github.com/dryvist/ansible-proxmox-apps/commit/b38aefa221b0f7008d55cc4e6f543427ff483cec))


### Bug Fixes

* **cribl_stream:** bounded retry backoff and capped queue for phoenix_otlp ([#2296](https://github.com/dryvist/ansible-proxmox-apps/issues/2296)) ([d59ea5b](https://github.com/dryvist/ansible-proxmox-apps/commit/d59ea5b6db967cc0f4f92eec05f141576c531434))
* **cribl_stream:** in_unpoller uses the prometheus source's targetList and interval ([#2298](https://github.com/dryvist/ansible-proxmox-apps/issues/2298)) ([b6097f3](https://github.com/dryvist/ansible-proxmox-apps/commit/b6097f3184a091d1c616b6410730e8de02f61e11))
* **cribl_stream:** preflight the upgrade artifacts and restart on failure ([#2297](https://github.com/dryvist/ansible-proxmox-apps/issues/2297)) ([2c6f18d](https://github.com/dryvist/ansible-proxmox-apps/commit/2c6f18d9c41e1522b6a3ff8ab26c3f2c27f49885))
* **ntfy_docker:** verify the ntfy-to-slack tarball with get_url's checksum URL ([#2295](https://github.com/dryvist/ansible-proxmox-apps/issues/2295)) ([5b6a84f](https://github.com/dryvist/ansible-proxmox-apps/commit/5b6a84f4e675c165361ee3a435833164e6f0b47e))
* **openbao_secrets:** declare the local-cloud path optional ([#2293](https://github.com/dryvist/ansible-proxmox-apps/issues/2293)) ([f4761d3](https://github.com/dryvist/ansible-proxmox-apps/commit/f4761d3fe6a5aec876e56f9a9a8673497e69688c))

## [4.54.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.53.0...v4.54.0) (2026-10-03)


### Features

* **baseline:** page the ntfy hub when rsyslog fails on infra guests ([#2279](https://github.com/dryvist/ansible-proxmox-apps/issues/2279)) ([6640cbf](https://github.com/dryvist/ansible-proxmox-apps/commit/6640cbfba02c1d7b1a1868268d215fad08ea184f))
* **budget-gate:** delegate the wall-clock gate to the shared collection ([#2184](https://github.com/dryvist/ansible-proxmox-apps/issues/2184)) ([4bf5016](https://github.com/dryvist/ansible-proxmox-apps/commit/4bf5016f79f35b2ad2f487a4181a057d4355ebdc))
* **homarr:** pin the app release and support multiple instances ([#2274](https://github.com/dryvist/ansible-proxmox-apps/issues/2274)) ([484fcb4](https://github.com/dryvist/ansible-proxmox-apps/commit/484fcb4eac1879aaff868243d30b817b19a2ee19))
* **ntfy:** fan every topic out to one all-alerts Slack channel ([#2276](https://github.com/dryvist/ansible-proxmox-apps/issues/2276)) ([da6761c](https://github.com/dryvist/ansible-proxmox-apps/commit/da6761c7476cf04727686c73f6192da6d7e5e4d6))
* **openbao:** add github-hermes App mount with visibility-split sets ([#2284](https://github.com/dryvist/ansible-proxmox-apps/issues/2284)) ([bafeb7c](https://github.com/dryvist/ansible-proxmox-apps/commit/bafeb7cc51cb0ab293a0df3f2b0a868ec2487d10))
* **openbao:** declare disclosure-denylist secret path and read policy ([#2177](https://github.com/dryvist/ansible-proxmox-apps/issues/2177)) ([8409382](https://github.com/dryvist/ansible-proxmox-apps/commit/8409382ee9d8ee2e286a999ffe883b9cb0e7ce55))
* **openbao:** split GitHub engine mounts per App ([#2080](https://github.com/dryvist/ansible-proxmox-apps/issues/2080)) ([1d3f421](https://github.com/dryvist/ansible-proxmox-apps/commit/1d3f42130b2cce77f4e7f1a4f07861c98d0af574))
* **openbao:** validate GitHub App webhook and installation settings ([#2107](https://github.com/dryvist/ansible-proxmox-apps/issues/2107)) ([d930462](https://github.com/dryvist/ansible-proxmox-apps/commit/d93046271b3819b746885eaf515508c2eecbb8cb))
* **postgres:** optional Patroni/etcd HA mode behind postgres_ha_manager ([#2189](https://github.com/dryvist/ansible-proxmox-apps/issues/2189)) ([6e2a7b6](https://github.com/dryvist/ansible-proxmox-apps/commit/6e2a7b67aae40c86310498ec4e4d4b84040b3a62))


### Bug Fixes

* **alerting:** ntfy hub stage order and deadman cleanup ([#2287](https://github.com/dryvist/ansible-proxmox-apps/issues/2287)) ([ce18276](https://github.com/dryvist/ansible-proxmox-apps/commit/ce18276d9f676fc3bc09d59762c384386256f516))
* **budget-gate:** run converge_gate by FQCN in a local play ([#2289](https://github.com/dryvist/ansible-proxmox-apps/issues/2289)) ([76a326c](https://github.com/dryvist/ansible-proxmox-apps/commit/76a326c7581d41630aec90045d7c96fb386eac4c))
* **homarr:** let the role-minted API and encryption keys resolve empty ([#2286](https://github.com/dryvist/ansible-proxmox-apps/issues/2286)) ([41f3aa3](https://github.com/dryvist/ansible-proxmox-apps/commit/41f3aa3ccc8e691554b03f5f037858bf7e30e88f))
* **openbao:** ai-admin administers login MFA ([b0046af](https://github.com/dryvist/ansible-proxmox-apps/commit/b0046af6b958c35ed42db32bfff8badd97d4b9a7))
* **openbao:** ai-admin administers login MFA ([c44e17f](https://github.com/dryvist/ansible-proxmox-apps/commit/c44e17f73f7f690d015a7b8e425c1d2e954b8d73))
* **openbao:** create the denylist entry metadata with put when absent ([#2273](https://github.com/dryvist/ansible-proxmox-apps/issues/2273)) ([c36717c](https://github.com/dryvist/ansible-proxmox-apps/commit/c36717ca0056ff4f6a2e30795c34aa44c36ee656))
* **openbao:** delegate the GitHub App check include to localhost ([#2270](https://github.com/dryvist/ansible-proxmox-apps/issues/2270)) ([eca5e70](https://github.com/dryvist/ansible-proxmox-apps/commit/eca5e70591d9305125c78b6e474836f8ba924a51))
* **openbao:** read the App install allowlist from the env document ([#2268](https://github.com/dryvist/ansible-proxmox-apps/issues/2268)) ([3998b70](https://github.com/dryvist/ansible-proxmox-apps/commit/3998b70435c0bc7b01ac3566f9cfc79ab2b80fdb))
* **openbao:** scrub environment-specific names from init tasks ([#2259](https://github.com/dryvist/ansible-proxmox-apps/issues/2259)) ([66e7ad9](https://github.com/dryvist/ansible-proxmox-apps/commit/66e7ad9b01cfad6917f13292a447bdad152ad43b))
* **openbao:** set ansible_become false on the delegated App check include ([#2271](https://github.com/dryvist/ansible-proxmox-apps/issues/2271)) ([03b450b](https://github.com/dryvist/ansible-proxmox-apps/commit/03b450bdfc17c02812ce4e4532178a43a7dc9050))
* replace environment-specific names with generic placeholders ([#2266](https://github.com/dryvist/ansible-proxmox-apps/issues/2266)) ([9407248](https://github.com/dryvist/ansible-proxmox-apps/commit/9407248b2593dcefccca760c94a58e61d951d9f7))
* **service_deadman:** publish to ntfy on state change, not every cycle ([#2280](https://github.com/dryvist/ansible-proxmox-apps/issues/2280)) ([f617995](https://github.com/dryvist/ansible-proxmox-apps/commit/f61799543046847c0d1f84b036a1dee16a04f2cf))


### Performance

* **openbao:** run the AppRole, SSH role and policy writes on openbao_cli_host ([620abca](https://github.com/dryvist/ansible-proxmox-apps/commit/620abca1ce43860792cbc97383090417ac77d5fb))
* **openbao:** run the AppRole, SSH role and policy writes on openbao_cli_host ([cc70ab6](https://github.com/dryvist/ansible-proxmox-apps/commit/cc70ab6d4222d12d8eff368ed54faa870aa841a2))

## [4.53.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.52.0...v4.53.0) (2026-10-02)


### Features

* **cribl_stream:** fan CriblMetrics internal metrics to VictoriaMetrics ([#2231](https://github.com/dryvist/ansible-proxmox-apps/issues/2231)) ([bf546bd](https://github.com/dryvist/ansible-proxmox-apps/commit/bf546bdfa8a68d42877b84aa1f47a2b49098e8ad))
* **cribl:** mirror dryvist cc-* pack releases to object storage ([03b999b](https://github.com/dryvist/ansible-proxmox-apps/commit/03b999b7116b2a0ec551928232c32c9638e324fd))
* **zammad,cribl_edge:** Security IDS group, svc-cribl identity, Edge IDS wiring ([#2257](https://github.com/dryvist/ansible-proxmox-apps/issues/2257)) ([52dd135](https://github.com/dryvist/ansible-proxmox-apps/commit/52dd135a2bb5d621cf24a642af52085eb32ec372))


### Bug Fixes

* **openbao:** bind the ai-sessions-backup AppRole to the workstation class ([7e0a7af](https://github.com/dryvist/ansible-proxmox-apps/commit/7e0a7af5490defedcbeddc2fb4decc00e7d04f6a))
* **openbao:** bind the ai-sessions-backup AppRole to the workstation class ([aac2976](https://github.com/dryvist/ansible-proxmox-apps/commit/aac297603929c15a00c18f92cfd038fc0b44f421))
* **openbao:** finish a rotation whose previous secret_id already expired ([#2258](https://github.com/dryvist/ansible-proxmox-apps/issues/2258)) ([c180fe9](https://github.com/dryvist/ansible-proxmox-apps/commit/c180fe954888e7431291cb812bd5c2c55697da68))
* **playbooks:** tag ai-VLAN PostgreSQL play with postgres ([#2252](https://github.com/dryvist/ansible-proxmox-apps/issues/2252)) ([cff650b](https://github.com/dryvist/ansible-proxmox-apps/commit/cff650b91def15c43759e7963f7f2ef6f4bb6aa1))
* **tests:** load real cribl_edge role defaults in template-render test ([#2208](https://github.com/dryvist/ansible-proxmox-apps/issues/2208)) ([04c9c38](https://github.com/dryvist/ansible-proxmox-apps/commit/04c9c381843cc49b04050ca189a8a066e9eb3579))

## [4.52.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.51.0...v4.52.0) (2026-09-28)


### Features

* **glance:** one board — fold the Network + Media page into Services ([#2243](https://github.com/dryvist/ansible-proxmox-apps/issues/2243)) ([4fb059d](https://github.com/dryvist/ansible-proxmox-apps/commit/4fb059ddc5cd1ecd545a2310f10c38f6c34165e6))


### Bug Fixes

* **openbao:** keep the nodes' seal key id when the environment sets none ([#2244](https://github.com/dryvist/ansible-proxmox-apps/issues/2244)) ([b4ffde1](https://github.com/dryvist/ansible-proxmox-apps/commit/b4ffde1888f4ee436e8ad6023810b97ab671aef2))

## [4.51.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.50.0...v4.51.0) (2026-09-27)


### Features

* **openbao:** generate a litellm-local-workstation router-key secret ([#2237](https://github.com/dryvist/ansible-proxmox-apps/issues/2237)) ([fec4fa5](https://github.com/dryvist/ansible-proxmox-apps/commit/fec4fa58cb909efd71c860340ab024383468bf71))

## [4.50.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.49.0...v4.50.0) (2026-09-27)


### Features

* **openbao:** add the litellm-local-workstation generated field ([3d699de](https://github.com/dryvist/ansible-proxmox-apps/commit/3d699de81c944dfce1ca4c9a73a0f5709805b25b))
* **openbao:** generate a litellm-local-workstation router-key secret ([b4a6b84](https://github.com/dryvist/ansible-proxmox-apps/commit/b4a6b8423c3c8ceb3e1768aceca63eb50ba38d37))

## [4.49.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.48.3...v4.49.0) (2026-09-25)


### Features

* **authelia,openbao:** seed a UI check service user with TOTP ([1b8649c](https://github.com/dryvist/ansible-proxmox-apps/commit/1b8649c674d1af2f292c338c5a83f24d973d9048))
* **prometheus:** scrape guest node_exporters into host_metrics ([#2160](https://github.com/dryvist/ansible-proxmox-apps/issues/2160)) ([b580eba](https://github.com/dryvist/ansible-proxmox-apps/commit/b580ebad69604ddc2d95ffbed225332b9f6e1966))
* **wall:** rotator slides, node-role naming, and Gatus monitoring coverage ([#2166](https://github.com/dryvist/ansible-proxmox-apps/issues/2166)) ([8ab4bb6](https://github.com/dryvist/ansible-proxmox-apps/commit/8ab4bb69f88c6f6fc8d3494c50200befd4f47d60))


### Bug Fixes

* **apt_cacher_ng:** one passthrough host list; add the CUDA and gh CLI repos ([#2163](https://github.com/dryvist/ansible-proxmox-apps/issues/2163)) ([5583016](https://github.com/dryvist/ansible-proxmox-apps/commit/5583016b699a45de0e8e8773e5856f01d943b6c3))
* **cribl_stream:** require the Splunk HEC token ([#2168](https://github.com/dryvist/ansible-proxmox-apps/issues/2168)) ([b0ea176](https://github.com/dryvist/ansible-proxmox-apps/commit/b0ea1767a35627d7e4dc07f92a6311535c90eb55))
* **cribl_stream:** VictoriaMetrics output backpressure and admin rotation restart ([#2156](https://github.com/dryvist/ansible-proxmox-apps/issues/2156)) ([9e233f5](https://github.com/dryvist/ansible-proxmox-apps/commit/9e233f55de53eb07d8ab14250af93460fc4cec89))
* **e2e:** split ingest family matrix into per-family jobs ([#2164](https://github.com/dryvist/ansible-proxmox-apps/issues/2164)) ([35b6132](https://github.com/dryvist/ansible-proxmox-apps/commit/35b613216b27cb06b5d3f1fb80d8fcc1fd107fd9))
* **inventory:** leave VMs published as started = false out of the converge ([#2161](https://github.com/dryvist/ansible-proxmox-apps/issues/2161)) ([339a8d6](https://github.com/dryvist/ansible-proxmox-apps/commit/339a8d61c537ef91b611c7a9e13eb4681fec72f0))
* **node_exporter:** stage tarball on the controller, never per-guest github.com ([#2162](https://github.com/dryvist/ansible-proxmox-apps/issues/2162)) ([483d378](https://github.com/dryvist/ansible-proxmox-apps/commit/483d378decc1776250daf95b7d8d9cfd42c5972f))

## [4.48.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.48.2...v4.48.3) (2026-09-25)


### Bug Fixes

* **node_exporter:** omit mount-namespace sandboxing inside containers ([#2153](https://github.com/dryvist/ansible-proxmox-apps/issues/2153)) ([226dbf2](https://github.com/dryvist/ansible-proxmox-apps/commit/226dbf2b82b38f340c3594175b00f1f47c564ee2))
* **wall:** keep nginx directory redirects relative behind Traefik ([#2155](https://github.com/dryvist/ansible-proxmox-apps/issues/2155)) ([ce37388](https://github.com/dryvist/ansible-proxmox-apps/commit/ce373885f4271f0d78d37353311743de8ee82478))

## [4.48.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.48.1...v4.48.2) (2026-09-25)


### Bug Fixes

* **openbao:** prove workstation-bound rotated pairs by lookup ([#2149](https://github.com/dryvist/ansible-proxmox-apps/issues/2149)) ([5379733](https://github.com/dryvist/ansible-proxmox-apps/commit/5379733529a0ceb5cffd9ed0481eb3f3a44bff1e))

## [4.48.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.48.0...v4.48.1) (2026-09-25)


### Bug Fixes

* **wall:** validate the nginx tree with a command task ([#2145](https://github.com/dryvist/ansible-proxmox-apps/issues/2145)) ([47324a2](https://github.com/dryvist/ansible-proxmox-apps/commit/47324a2b60a9cf423e2217b799ea381c29c9ffb1))

## [4.48.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.47.4...v4.48.0) (2026-09-25)


### Features

* **wall:** serve the server-room wall ([#2139](https://github.com/dryvist/ansible-proxmox-apps/issues/2139)) ([e7b585a](https://github.com/dryvist/ansible-proxmox-apps/commit/e7b585a57f47b4e3f3053fbcb038c3180c9d1144))


### Bug Fixes

* **status_stack:** probe SSO-gated catalog rows at the guest ([#2136](https://github.com/dryvist/ansible-proxmox-apps/issues/2136)) ([ba88f95](https://github.com/dryvist/ansible-proxmox-apps/commit/ba88f9522c7ea63e9a40886b38d168a0aa851d37))

## [4.47.4](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.47.3...v4.47.4) (2026-09-25)


### Bug Fixes

* **openbao:** stop requiring the optional slack-admin pair in the env prefetch ([#2135](https://github.com/dryvist/ansible-proxmox-apps/issues/2135)) ([d823347](https://github.com/dryvist/ansible-proxmox-apps/commit/d8233474ea06c0c80fdcbb295e017df0276c247c))

## [4.47.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.47.2...v4.47.3) (2026-09-24)


### Bug Fixes

* **openbao:** skip the Doppler sync-token read on a seed run ([#2131](https://github.com/dryvist/ansible-proxmox-apps/issues/2131)) ([5346397](https://github.com/dryvist/ansible-proxmox-apps/commit/534639707a05d1359790c8eca43d7f1e69e3f77f))

## [4.47.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.47.1...v4.47.2) (2026-09-24)


### Bug Fixes

* **openbao:** read the rotator's Doppler target from the platform env doc ([#2127](https://github.com/dryvist/ansible-proxmox-apps/issues/2127)) ([81b705a](https://github.com/dryvist/ansible-proxmox-apps/commit/81b705a4d591c370859fc9521149ef8cf211c24f))

## [4.47.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.47.0...v4.47.1) (2026-09-24)


### Bug Fixes

* **openbao:** republish rotated workstation AppRole pairs into Doppler ([#2120](https://github.com/dryvist/ansible-proxmox-apps/issues/2120)) ([1d00490](https://github.com/dryvist/ansible-proxmox-apps/commit/1d00490294abcaa5eb85ae9e5ff9d583c0388acf))

## [4.47.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.46.0...v4.47.0) (2026-09-24)


### Features

* **openbao_secrets:** accept an operator AppRole pair as the last fallback ([#2101](https://github.com/dryvist/ansible-proxmox-apps/issues/2101)) ([9726778](https://github.com/dryvist/ansible-proxmox-apps/commit/972677863955611d83cee0acc96a14bd192be7fa))
* **openbao:** add a seed-only entry point runnable in either auth mode ([#2118](https://github.com/dryvist/ansible-proxmox-apps/issues/2118)) ([87147a4](https://github.com/dryvist/ansible-proxmox-apps/commit/87147a4dd6dc006fc34712f4bd5236a86f3c8d49))
* **openbao:** add a seed-only mode to the AppRole rotation playbook ([#2112](https://github.com/dryvist/ansible-proxmox-apps/issues/2112)) ([184d9fd](https://github.com/dryvist/ansible-proxmox-apps/commit/184d9fdd78332a17be85a7ae5fcfdb8313be3ac2))
* **openbao:** add an agent workstation AppRole ([#2106](https://github.com/dryvist/ansible-proxmox-apps/issues/2106)) ([4c7fc33](https://github.com/dryvist/ansible-proxmox-apps/commit/4c7fc3311a70ce5f612a57e51c0d706d4ab5b585))
* **openbao:** add an operator workstation AppRole ([#2097](https://github.com/dryvist/ansible-proxmox-apps/issues/2097)) ([695c066](https://github.com/dryvist/ansible-proxmox-apps/commit/695c066ad0503902fbc73774a9ba483008004266))
* **openbao:** attach GitHub and AI read tiers to the workstation identities ([#2111](https://github.com/dryvist/ansible-proxmox-apps/issues/2111)) ([41ffb43](https://github.com/dryvist/ansible-proxmox-apps/commit/41ffb43fcd983268daeeb23acfde7afb8ae5d745))
* **openbao:** generate a scoped router key for langfuse ([#2105](https://github.com/dryvist/ansible-proxmox-apps/issues/2105)) ([3c8c8ec](https://github.com/dryvist/ansible-proxmox-apps/commit/3c8c8ec44d036ac0e17048c6a24ff38f1d8c7b84))
* **openbao:** generate scoped router keys for agentgateway, dify, llamaindex ([#2104](https://github.com/dryvist/ansible-proxmox-apps/issues/2104)) ([219a3fa](https://github.com/dryvist/ansible-proxmox-apps/commit/219a3fa63aee9431966eb1fe365c1b99e782df23))
* **openbao:** grant the agent workstation AppRole the vikunja MCP read policy ([#2108](https://github.com/dryvist/ansible-proxmox-apps/issues/2108)) ([55cb261](https://github.com/dryvist/ansible-proxmox-apps/commit/55cb2610dd9bd8a04ba190a5591d3b5c8dbf1ced))
* **openbao:** let the agent workstation identity run converges ([#2115](https://github.com/dryvist/ansible-proxmox-apps/issues/2115)) ([64cd5c0](https://github.com/dryvist/ansible-proxmox-apps/commit/64cd5c0cfcb23218fae6b363a664594e402b72a8))
* **openbao:** read machine-identity AppRole pairs from the env document in a prefetch play ([#2113](https://github.com/dryvist/ansible-proxmox-apps/issues/2113)) ([2959c59](https://github.com/dryvist/ansible-proxmox-apps/commit/2959c5941859cd85012330200da71ad033b21a49))
* **rotate-key:** add opt-in rotate_prefix for sk-prefixed router keys ([#2103](https://github.com/dryvist/ansible-proxmox-apps/issues/2103)) ([d07e0d7](https://github.com/dryvist/ansible-proxmox-apps/commit/d07e0d7a58a7d20ea7ab0165dfc54d8224d287ac))
* **vikunja:** mint a narrow dispatch-queue token and publish it to its own path ([#2109](https://github.com/dryvist/ansible-proxmox-apps/issues/2109)) ([7c5e900](https://github.com/dryvist/ansible-proxmox-apps/commit/7c5e9004b0e9d046da2d34f26fb468424cbe191c))


### Bug Fixes

* **homarr:** authenticate the installer's release fetch in CI ([#2116](https://github.com/dryvist/ansible-proxmox-apps/issues/2116)) ([8c72c98](https://github.com/dryvist/ansible-proxmox-apps/commit/8c72c98d4c322a3150cb58b84d2e0ecffbbd3003))
* **homarr:** key-gate every media integration by one rule ([#2098](https://github.com/dryvist/ansible-proxmox-apps/issues/2098)) ([06b8708](https://github.com/dryvist/ansible-proxmox-apps/commit/06b8708642223aee6ff9cc112fa68abd48618c70))
* **homarr:** make the Sonarr integration optional, mirroring Proxmox ([#2090](https://github.com/dryvist/ansible-proxmox-apps/issues/2090)) ([72b4382](https://github.com/dryvist/ansible-proxmox-apps/commit/72b4382750ebc3acab17be57fe0347a5195b8e42))
* **openbao:** keep the existing static-seal key when none is supplied ([#2102](https://github.com/dryvist/ansible-proxmox-apps/issues/2102)) ([5bd2dcb](https://github.com/dryvist/ansible-proxmox-apps/commit/5bd2dcb2f880527ed49c96c36794259a4ab3fef0))
* **rotate-key:** accept 204 from the metadata stamp PATCH ([#2110](https://github.com/dryvist/ansible-proxmox-apps/issues/2110)) ([06e5f75](https://github.com/dryvist/ansible-proxmox-apps/commit/06e5f75bcb01121d7487748c8e7df7887864fd46))
* **run-ansible:** resolve shellcheck SC2001 in the recap check ([#2114](https://github.com/dryvist/ansible-proxmox-apps/issues/2114)) ([89c9118](https://github.com/dryvist/ansible-proxmox-apps/commit/89c911887b7d3fb28eaae36acca8dc858f17e853))
* **secrets:** publish bao_media_secrets to every host in the pre-fetch play ([#2100](https://github.com/dryvist/ansible-proxmox-apps/issues/2100)) ([426b8dc](https://github.com/dryvist/ansible-proxmox-apps/commit/426b8dc109af4f53be92575c0ca3ffbd6a84f9c0))
* **service_deadman,vikunja,unifi_metrics:** no_log on secret-rendering templates ([#2119](https://github.com/dryvist/ansible-proxmox-apps/issues/2119)) ([d90d8b9](https://github.com/dryvist/ansible-proxmox-apps/commit/d90d8b9d680a11a6f8b9475cbfc814b4f9034a9c))
* **tests:** load classify tasks in liveness test; store-neutral role messages ([#2095](https://github.com/dryvist/ansible-proxmox-apps/issues/2095)) ([c5ef772](https://github.com/dryvist/ansible-proxmox-apps/commit/c5ef772b73fc08be21d5525977bebfe504240275))
* **vikunja:** coerce the stale-token id to a string before length check ([#2096](https://github.com/dryvist/ansible-proxmox-apps/issues/2096)) ([ca8cf45](https://github.com/dryvist/ansible-proxmox-apps/commit/ca8cf45a26177e12ba7803ed7589f28be5c1fac2))
* **vikunja:** point the bridge token liveness probe at an in-scope route ([#2099](https://github.com/dryvist/ansible-proxmox-apps/issues/2099)) ([a6ea165](https://github.com/dryvist/ansible-proxmox-apps/commit/a6ea1651f851101d19909da8f987ee7cc8a78070))
* **vikunja:** verify the stored bridge token before skipping the mint ([#2093](https://github.com/dryvist/ansible-proxmox-apps/issues/2093)) ([893bfba](https://github.com/dryvist/ansible-proxmox-apps/commit/893bfba81b7b4d5f44805fa6e7e1d1b814626165))

## [4.46.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.45.0...v4.46.0) (2026-09-23)


### Features

* **openbao:** update vikunja-mcp AppRole declaration ([fe3ac20](https://github.com/dryvist/ansible-proxmox-apps/commit/fe3ac20fe25b0078517a59305bda96f8a54db76b))


### Bug Fixes

* **apt_cacher_ng:** allow HTTPS passthrough for deb.nodesource.com ([#2088](https://github.com/dryvist/ansible-proxmox-apps/issues/2088)) ([91b6318](https://github.com/dryvist/ansible-proxmox-apps/commit/91b6318175b1307571ce1bfc172c3325c09ef6b2))
* **vikunja:** give the donna bridge identity its own OpenBao secret path ([#2087](https://github.com/dryvist/ansible-proxmox-apps/issues/2087)) ([39f2a33](https://github.com/dryvist/ansible-proxmox-apps/commit/39f2a33de33de2a0b7f4947760f88b0b13d09791))

## [4.45.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.44.0...v4.45.0) (2026-09-23)


### Features

* **dashboards:** audience split (UI/API) and distinguishable titles ([#2082](https://github.com/dryvist/ansible-proxmox-apps/issues/2082)) ([161d660](https://github.com/dryvist/ansible-proxmox-apps/commit/161d660c4bc2ccc057470d0e7f87127514c7e8aa))
* **openbao:** move policy-sync to an inert openbao-policy-sync AppRole ([#2079](https://github.com/dryvist/ansible-proxmox-apps/issues/2079)) ([275ca5c](https://github.com/dryvist/ansible-proxmox-apps/commit/275ca5cc11d7a22dbdfe714b133e7c5c171a19ad))


### Bug Fixes

* **openbao:** grant the rotate policy's missing role-id/lookup reads ([#2081](https://github.com/dryvist/ansible-proxmox-apps/issues/2081)) ([d8adee7](https://github.com/dryvist/ansible-proxmox-apps/commit/d8adee79c034f10028a5cb6b4fa134f67ac6b42e))

## [4.44.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.43.0...v4.44.0) (2026-09-23)


### Features

* **openbao:** docs publisher policy reads one app bucket ([#2073](https://github.com/dryvist/ansible-proxmox-apps/issues/2073)) ([957ba56](https://github.com/dryvist/ansible-proxmox-apps/commit/957ba5614ef438547dc7c49f49b74e8e34acbf68))
* **openbao:** let claude-identity rotate its own secret_id ([#2074](https://github.com/dryvist/ansible-proxmox-apps/issues/2074)) ([dad2d66](https://github.com/dryvist/ansible-proxmox-apps/commit/dad2d6683a859f28cf849028a68181b2a72ea9ce))
* **vikunja:** publish MCP token to OpenBao with a scoped reader AppRole ([#2054](https://github.com/dryvist/ansible-proxmox-apps/issues/2054)) ([0ea2d54](https://github.com/dryvist/ansible-proxmox-apps/commit/0ea2d54e8c48a324b1746f6d23a83f80852cb64f))

## [4.43.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.42.0...v4.43.0) (2026-09-23)


### Features

* **inventory:** resolve each LXC container's current node ([#2061](https://github.com/dryvist/ansible-proxmox-apps/issues/2061)) ([00bc824](https://github.com/dryvist/ansible-proxmox-apps/commit/00bc824e74dd79f253c46ca757036165d72fef9a))
* **openbao:** policy-sync keeps the reconcile policy in step on plane converges ([#2068](https://github.com/dryvist/ansible-proxmox-apps/issues/2068)) ([f4409b1](https://github.com/dryvist/ansible-proxmox-apps/commit/f4409b1dbb4614ba53e0c8942a2442deee473214))
* **openbao:** self-bootstrapping github-admin-claude with an org-admin set ([#2067](https://github.com/dryvist/ansible-proxmox-apps/issues/2067)) ([46d49e5](https://github.com/dryvist/ansible-proxmox-apps/commit/46d49e5150d1f6a8c79f77817c064910e90fd6f7))
* **vikunja:** add data-driven Hermes bridge identity mechanism ([#2062](https://github.com/dryvist/ansible-proxmox-apps/issues/2062)) ([d9004cd](https://github.com/dryvist/ansible-proxmox-apps/commit/d9004cd42c4d02b8cdd991d90bb5704595cfdafd))


### Bug Fixes

* **cribl_stream:** bound live outputs read ([9c609c5](https://github.com/dryvist/ansible-proxmox-apps/commit/9c609c5db083263b3fcbc25595c338601ea653ef))
* **inventory:** use command module and filter decommissioned nodes for LXC placement ([#2063](https://github.com/dryvist/ansible-proxmox-apps/issues/2063)) ([860faee](https://github.com/dryvist/ansible-proxmox-apps/commit/860faeedb9a07974b0e1512da8b4fa46a494eff1))
* **zot_registry:** verify the binary against the release sha256 list ([#2058](https://github.com/dryvist/ansible-proxmox-apps/issues/2058)) ([70e0ed1](https://github.com/dryvist/ansible-proxmox-apps/commit/70e0ed1c48741210e2b0b5942c75c9ccd832813c))

## [4.42.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.41.0...v4.42.0) (2026-09-23)


### Features

* **openbao:** add inert github-admin-claude repo-create AppRole ([#2055](https://github.com/dryvist/ansible-proxmox-apps/issues/2055)) ([84200c3](https://github.com/dryvist/ansible-proxmox-apps/commit/84200c3d41f295fa36a4c1a3e00ca94dff0785d0))
* **openbao:** add Prometheus telemetry and scrape target ([#2051](https://github.com/dryvist/ansible-proxmox-apps/issues/2051)) ([bb7320d](https://github.com/dryvist/ansible-proxmox-apps/commit/bb7320d6e46dd84a3be9062b86d81729a1a0cbd0))
* **openbao:** generate a litellm-local router-key secret ([#2046](https://github.com/dryvist/ansible-proxmox-apps/issues/2046)) ([037f0b8](https://github.com/dryvist/ansible-proxmox-apps/commit/037f0b8c3fd85793d603b611fe27db0f80fcb18b))
* **openbao:** grant tofu-proxmox read on ssh-client-ca config ([#2043](https://github.com/dryvist/ansible-proxmox-apps/issues/2043)) ([e531dc3](https://github.com/dryvist/ansible-proxmox-apps/commit/e531dc3a90e7844e8d39127647b9bec231ab126f))
* **openbao:** rotate domain AppRole secret_ids under a dedicated identity ([#2040](https://github.com/dryvist/ansible-proxmox-apps/issues/2040)) ([c3f1dbf](https://github.com/dryvist/ansible-proxmox-apps/commit/c3f1dbf5f4adfe88ce9ae04124fa8c30d4d7f5ac))
* **traefik:** add loadBalancer strategy and a dashboard opt-out ([#2050](https://github.com/dryvist/ansible-proxmox-apps/issues/2050)) ([d12522e](https://github.com/dryvist/ansible-proxmox-apps/commit/d12522eb3a248ba846a940d95ad75aa20d2740b3))
* **traefik:** render a failover service for routes carrying failover_fallback ([#2039](https://github.com/dryvist/ansible-proxmox-apps/issues/2039)) ([68a6fe2](https://github.com/dryvist/ansible-proxmox-apps/commit/68a6fe200e58219614d107b8a7cc423e1e18dfe9))
* **traefik:** render an optional per-router root redirect ([#2048](https://github.com/dryvist/ansible-proxmox-apps/issues/2048)) ([dc28d07](https://github.com/dryvist/ansible-proxmox-apps/commit/dc28d0727476fd46bea8b0a3efe569caaece36eb))


### Bug Fixes

* **ansible:** fail fast on a host that goes dark mid-task ([#2033](https://github.com/dryvist/ansible-proxmox-apps/issues/2033)) ([b9f31a1](https://github.com/dryvist/ansible-proxmox-apps/commit/b9f31a18b05c500049f77a8af30a809b30b19d5e))
* **apt_proxy:** route HTTPS apt sources through the cache too ([#2041](https://github.com/dryvist/ansible-proxmox-apps/issues/2041)) ([5ce9daf](https://github.com/dryvist/ansible-proxmox-apps/commit/5ce9daf317dffdb692b1efd7a82efa27e4760050))
* **docker_engine:** never restart Docker on the Semaphore plane host ([#2036](https://github.com/dryvist/ansible-proxmox-apps/issues/2036)) ([45e41ce](https://github.com/dryvist/ansible-proxmox-apps/commit/45e41cee0ee26d50148ef357b4ded63e7a11d6c5))
* **glance:** keep the v-prefix on version write-back ([#2053](https://github.com/dryvist/ansible-proxmox-apps/issues/2053)) ([4021b95](https://github.com/dryvist/ansible-proxmox-apps/commit/4021b959a6e403b23b2a8be691fad3dffe8422cb))
* **isolation:** convert unreachable to a rescuable failure in isolated plays ([#2045](https://github.com/dryvist/ansible-proxmox-apps/issues/2045)) ([7e60cfa](https://github.com/dryvist/ansible-proxmox-apps/commit/7e60cfacae6fb486a1b99dcb1b25bd80d23b5873))
* **isolation:** gather facts inside the block, not before it ([#2044](https://github.com/dryvist/ansible-proxmox-apps/issues/2044)) ([0a0a6a3](https://github.com/dryvist/ansible-proxmox-apps/commit/0a0a6a3bd6dda42798978c781795f0d88ce2e939))
* **molecule:** give plane_host to scenarios instead of a repeated default ([#2042](https://github.com/dryvist/ansible-proxmox-apps/issues/2042)) ([468567e](https://github.com/dryvist/ansible-proxmox-apps/commit/468567e4bdf97c2f0c2002dff996b2b1ea88feda))
* **postgres:** keep WAL archiving off when pgBackRest credentials are unset ([#2037](https://github.com/dryvist/ansible-proxmox-apps/issues/2037)) ([9c36da1](https://github.com/dryvist/ansible-proxmox-apps/commit/9c36da17e1e23158b1af8ec88b6da23bfdde5427))
* **zammad:** stop redoing the unpack on every converge ([#2049](https://github.com/dryvist/ansible-proxmox-apps/issues/2049)) ([5c36251](https://github.com/dryvist/ansible-proxmox-apps/commit/5c362512c356fbc0faa9819815fdff31eebae9be))
* **zammad:** wire splunk/ntfy API tokens to OpenBao ([#2052](https://github.com/dryvist/ansible-proxmox-apps/issues/2052)) ([4441d6c](https://github.com/dryvist/ansible-proxmox-apps/commit/4441d6c5aab2ed830807c1f846980d96dac8945c))

## [4.41.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.40.0...v4.41.0) (2026-09-22)


### Features

* **openbao:** seed open-llm's vikunja/zammad MCP URLs from OpenBao ([f22ada1](https://github.com/dryvist/ansible-proxmox-apps/commit/f22ada127d3be8e85b159118fccdf9140bf95b70))
* **openbao:** seed open-llm's vikunja/zammad MCP URLs from OpenBao ([9657a6b](https://github.com/dryvist/ansible-proxmox-apps/commit/9657a6b8a67b23ead9c5a6a37ed979f06d2de625))


### Bug Fixes

* **cribl_stream:** reconcile VictoriaMetrics remote write ([b36bf6b](https://github.com/dryvist/ansible-proxmox-apps/commit/b36bf6b1cf4e68b8271a99e7d5a5ed198be1990c))
* **object_storage:** rewrite the sidecar's filename token to the mirrored key ([c42e807](https://github.com/dryvist/ansible-proxmox-apps/commit/c42e8075d74b776d11c6197c916e91d8ac685c3e))
* **object_storage:** rewrite the sidecar's filename token to the mirrored key ([9dd16d5](https://github.com/dryvist/ansible-proxmox-apps/commit/9dd16d58896a04535647f5051dc87ae69f334469))

## [4.40.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.39.1...v4.40.0) (2026-09-21)


### Features

* **ci-gate:** make Jev authoritative for Molecule and e2e ([7d9b353](https://github.com/dryvist/ansible-proxmox-apps/commit/7d9b3538e7e054ad836906d6d42612db5420c556))
* **ci-gate:** make Jev authoritative for Molecule and e2e ([2835055](https://github.com/dryvist/ansible-proxmox-apps/commit/2835055b0b21044f37688f06660e60f9de80b3db))
* **ci:** route the runner hosts and Molecule containers through the build caches ([390bf24](https://github.com/dryvist/ansible-proxmox-apps/commit/390bf249f36e4807db9686c3ba9e8b4f294d49bb))
* **ci:** route the runner hosts and Molecule containers through the build caches ([b829a27](https://github.com/dryvist/ansible-proxmox-apps/commit/b829a270dddb6dc330a4c3a180a9de4f3500cd45))
* **cribl_stream:** route Cribl's own internal logs and metrics to Splunk ([9be59a3](https://github.com/dryvist/ansible-proxmox-apps/commit/9be59a308686e7433951a76577f6d102cd771ae2))
* **cribl_stream:** route Cribl's own internal logs and metrics to Splunk ([5376262](https://github.com/dryvist/ansible-proxmox-apps/commit/537626276d09548b0355eaa1cbb132157f5d55f1))
* **github_runner:** build the Molecule base image once per host and hand it to every scenario ([#1987](https://github.com/dryvist/ansible-proxmox-apps/issues/1987)) ([5df1617](https://github.com/dryvist/ansible-proxmox-apps/commit/5df16177167bdb36f077a7fe709293f7f42f74b8))
* **github_runner:** dedicate review slots via a review label ([2510b6e](https://github.com/dryvist/ansible-proxmox-apps/commit/2510b6ea2d7c1a775894388aa8f2a013c2cb92e4))
* **github_runner:** dedicate review slots via a review label ([2ed9be9](https://github.com/dryvist/ansible-proxmox-apps/commit/2ed9be96a6566fea0674f30d7e162fcd214d4f6b))
* **github_runner:** run Molecule on the upstream image, drop the custom build ([#2005](https://github.com/dryvist/ansible-proxmox-apps/issues/2005)) ([a714ebe](https://github.com/dryvist/ansible-proxmox-apps/commit/a714ebed5f401c1de52c5a7e16dc07615036bf2a))
* **github-exporter:** deploy github_exporter for CI runner metrics ([fac8042](https://github.com/dryvist/ansible-proxmox-apps/commit/fac80421c6ca62d059879b17c2fda136aaeebc95))
* **github-exporter:** deploy promhippie/github_exporter for CI runner metrics ([fc3acce](https://github.com/dryvist/ansible-proxmox-apps/commit/fc3accecd3b5f0bad097913c7edee1ac5787f193))
* **github-runner-arc:** add ARC pilot role (k3s + gha-runner-scale-set) ([133dd1c](https://github.com/dryvist/ansible-proxmox-apps/commit/133dd1cbf2fafca6242d33f43bcadd127fda97da))
* **github-runner-arc:** add ARC pilot role (k3s + gha-runner-scale-set) ([d53c543](https://github.com/dryvist/ansible-proxmox-apps/commit/d53c543562f2a3164c6b011b3b7aab2192bcd1e1))
* **github-runner-arc:** enable metrics, custom runner labels, chart pin tracking ([9d0d6d6](https://github.com/dryvist/ansible-proxmox-apps/commit/9d0d6d62ad858c24562b89f90218bd0acc593950))
* **github-runner-arc:** ship k3s container logs, native kubelet rotation ([3cd581f](https://github.com/dryvist/ansible-proxmox-apps/commit/3cd581fa94d120bb60a8208d71a2c6b7d9628d73))
* **github-runner:** raise concurrency on the two active CI guests ([da277d9](https://github.com/dryvist/ansible-proxmox-apps/commit/da277d965505d88efc19c324d92705796b8a46ca))
* **grafana:** verify provisioned alert rules are loaded and evaluating ([a8297b5](https://github.com/dryvist/ansible-proxmox-apps/commit/a8297b5be5871310b669a22c4f72b7afee941dc1))
* **grafana:** verify provisioned alert rules are loaded and evaluating ([f01b3e4](https://github.com/dryvist/ansible-proxmox-apps/commit/f01b3e41a750312a65802d168dd0fb0747813e8f))
* **openbao:** add a read-only github-exporter GitHub App tier ([403fa93](https://github.com/dryvist/ansible-proxmox-apps/commit/403fa9340fcf918d28cffeeee2223820bea3fb4d))
* **openbao:** add a read-only github-exporter GitHub App tier ([6b0c3f9](https://github.com/dryvist/ansible-proxmox-apps/commit/6b0c3f929e2aff2b4fa1493e6703eba04bca0242))
* **openbao:** add open-llm's public-repo write permission set ([ff592dd](https://github.com/dryvist/ansible-proxmox-apps/commit/ff592dd0d318fb4260262292985439dce6c56d17))
* **openbao:** add read-only open-llm AppRole ([1ecc79d](https://github.com/dryvist/ansible-proxmox-apps/commit/1ecc79d1236083b7911f913e151d8ebed121f9f0))
* **openbao:** add read-only open-llm AppRole for the successor harness ([b36a8e9](https://github.com/dryvist/ansible-proxmox-apps/commit/b36a8e90af20ce8ffbe86ceac3ae73d877c2330a))
* **openbao:** generate the github-actions-oss router key under apps ([f9144be](https://github.com/dryvist/ansible-proxmox-apps/commit/f9144be3278695804468bef1011b180713438426))
* **openbao:** generate the github-actions-public router key under apps ([64bff6c](https://github.com/dryvist/ansible-proxmox-apps/commit/64bff6ce4c762ff77d7815f6149d0ac65a1d4b3f))
* **openbao:** mint a dedicated router key for Hindsight ([a4445dc](https://github.com/dryvist/ansible-proxmox-apps/commit/a4445dc71a75a126b747fcbfd250c9ebddbab31e))
* **openbao:** mint a dedicated router key for Hindsight ([abbd989](https://github.com/dryvist/ansible-proxmox-apps/commit/abbd9897096ed64bd655e5bdf4a61ac520c9ba03))
* **openbao:** mint dedicated router key for n8n ([#2011](https://github.com/dryvist/ansible-proxmox-apps/issues/2011)) ([67ed768](https://github.com/dryvist/ansible-proxmox-apps/commit/67ed76897893b86cce98e1fba1a9d63715ca3dec))
* **openbao:** promote open-llm's KV bucket, fix policy path ([4caa905](https://github.com/dryvist/ansible-proxmox-apps/commit/4caa905bd874b0559261da586c3ae4f333936a94))
* **prometheus_stack,grafana_stack:** scrape and visualize llama-swap metrics ([568ffa8](https://github.com/dryvist/ansible-proxmox-apps/commit/568ffa828b1e4fba31c8a8559ef97e5f24103146))
* **prometheus_stack,grafana_stack:** scrape and visualize llama-swap metrics ([cc64cc6](https://github.com/dryvist/ansible-proxmox-apps/commit/cc64cc65d5bc7ac194dbcc5a1a5550dc182c73a9))
* **prometheus:** add a named ARC listener scrape job placeholder ([7cdf028](https://github.com/dryvist/ansible-proxmox-apps/commit/7cdf02879e8be88b060ed18851d766528ef5c335))
* **prometheus:** assert scrape targets are up in the verify playbook ([#1977](https://github.com/dryvist/ansible-proxmox-apps/issues/1977)) ([716f6e7](https://github.com/dryvist/ansible-proxmox-apps/commit/716f6e7712862b983cb0e74e33c195a424f378ac))


### Bug Fixes

* **apt_cacher_ng:** guard the first install against a vendor-config service start ([#1982](https://github.com/dryvist/ansible-proxmox-apps/issues/1982)) ([57c00cd](https://github.com/dryvist/ansible-proxmox-apps/commit/57c00cd3ec214ed25d28423a5f1679975bb7d601))
* **apt_cacher_ng:** resolve upstream mirrors through DNS, never a hosts-file pin ([#1980](https://github.com/dryvist/ansible-proxmox-apps/issues/1980)) ([1d07a75](https://github.com/dryvist/ansible-proxmox-apps/commit/1d07a750e9df50127616993e23f0b0ab103cf6c1))
* **apt_cacher_ng:** restart the daemon when a hosts-file pin is stripped ([#1981](https://github.com/dryvist/ansible-proxmox-apps/issues/1981)) ([d7b3ccb](https://github.com/dryvist/ansible-proxmox-apps/commit/d7b3ccbc7497ce5b09d8656e51f5f0741b288c07))
* **authelia:** verify release checksum from signed manifest, drop stale pin ([33f046c](https://github.com/dryvist/ansible-proxmox-apps/commit/33f046c26c79db9bbf9cfc76e280b6778b56f52f))
* **authelia:** verify release checksum from signed manifest, drop stale pin ([36d6bc3](https://github.com/dryvist/ansible-proxmox-apps/commit/36d6bc389ebbddb61578ba39115da482022af46a))
* **budget-gate:** bracket the verify and validate playbooks with the wall-clock gate ([#1964](https://github.com/dryvist/ansible-proxmox-apps/issues/1964)) ([06a2088](https://github.com/dryvist/ansible-proxmox-apps/commit/06a20884826200775791d0df51b69a1f4684f571))
* **ci-gate:** !cancelled() - a failed jev job was skipping Molecule/e2e ([75fec76](https://github.com/dryvist/ansible-proxmox-apps/commit/75fec7649d756c561d3c786cc1a79d7904239a57))
* **ci:** cache Galaxy collections in the Molecule and inventory-contract workflows ([96dcabe](https://github.com/dryvist/ansible-proxmox-apps/commit/96dcabef27db86c53555dcad66849451b4c21dc2))
* **ci:** cache Galaxy collections in the Molecule and inventory-contract workflows ([48eb431](https://github.com/dryvist/ansible-proxmox-apps/commit/48eb431b6c8d3d499e1992a0eb94b186fbb67b2f))
* **ci:** forward the router secrets to ai-pr-care with secrets: inherit ([4e97e65](https://github.com/dryvist/ansible-proxmox-apps/commit/4e97e65edf579ef2d5c6f405990545fe6fb3d19e))
* **ci:** forward the router secrets to ai-pr-care with secrets: inherit ([0170f1b](https://github.com/dryvist/ansible-proxmox-apps/commit/0170f1b71d3bcd78648de5787d846c8ee7ae785c))
* **ci:** keep every file under the token ceiling ([40f0b57](https://github.com/dryvist/ansible-proxmox-apps/commit/40f0b57afc6b146ad06fa70e02063d04b54c73ba))
* **ci:** restore the develop gate ([6e4952f](https://github.com/dryvist/ansible-proxmox-apps/commit/6e4952fcec04e43dad609149efedb20742dbd51a))
* **ci:** restore the develop gate after the build-cache and runner-pool merges ([ebf5a4c](https://github.com/dryvist/ansible-proxmox-apps/commit/ebf5a4c63d1d935b4971b1bbc7d218ee4c8d7386))
* **ci:** run Molecule/Template Rendering on hosted runners for public repos ([#2006](https://github.com/dryvist/ansible-proxmox-apps/issues/2006)) ([4a0434f](https://github.com/dryvist/ansible-proxmox-apps/commit/4a0434f0aa25a7ad5db78e44d75e11b786fc4669))
* **ci:** run the inventory contract on hosted runners for public repos ([#2012](https://github.com/dryvist/ansible-proxmox-apps/issues/2012)) ([fec9900](https://github.com/dryvist/ansible-proxmox-apps/commit/fec990005b733c036b256c00eb82d2cdaf08c75d))
* **ci:** shared molecule inputs re-run every scenario ([#2008](https://github.com/dryvist/ansible-proxmox-apps/issues/2008)) ([afd7d96](https://github.com/dryvist/ansible-proxmox-apps/commit/afd7d963a760334a57da7254a5532559d3068bf7))
* **ci:** stop inventory changes selecting every Molecule scenario ([07c8b70](https://github.com/dryvist/ansible-proxmox-apps/commit/07c8b705f9034574f06cd0deb5d789ee7421a1cc))
* **ci:** stop inventory changes selecting every Molecule scenario ([cf56327](https://github.com/dryvist/ansible-proxmox-apps/commit/cf56327bf8752ba0973a25ea3ad2671784827f6d))
* **cribl_stream:** drop LLM-observability sinks under backpressure ([#1962](https://github.com/dryvist/ansible-proxmox-apps/issues/1962)) ([31bc6c2](https://github.com/dryvist/ansible-proxmox-apps/commit/31bc6c277f85596940299b23b70f6f7d08b3f8b2))
* **cribl_stream:** manage the admin login through the converge ([#1961](https://github.com/dryvist/ansible-proxmox-apps/issues/1961)) ([db19f26](https://github.com/dryvist/ansible-proxmox-apps/commit/db19f267293ddeb36a98ab7cf833129ae663879c))
* **cribl_stream:** pin the current GA version and enforce it on converge ([#2003](https://github.com/dryvist/ansible-proxmox-apps/issues/2003)) ([b4fe872](https://github.com/dryvist/ansible-proxmox-apps/commit/b4fe872fce6ebc740c2c6a7491196676b7eb1652))
* **cribl_stream:** size Worker Processes from the guest's declared RAM ([#1996](https://github.com/dryvist/ansible-proxmox-apps/issues/1996)) ([a04c895](https://github.com/dryvist/ansible-proxmox-apps/commit/a04c8958f262557d7f9f6b1b26e5bea90391a545))
* **cribl_stream:** strip valueless OTLP attributes with a Code function, not Eval ([#2015](https://github.com/dryvist/ansible-proxmox-apps/issues/2015)) ([341e24f](https://github.com/dryvist/ansible-proxmox-apps/commit/341e24fd78040a18127647d7d217bd0e136e5e82))
* **docker:** set journald as the daemon-wide default log driver ([1fff722](https://github.com/dryvist/ansible-proxmox-apps/commit/1fff72240ae2a372a82f3ee664467b67aed0e72e))
* **docker:** set journald as the daemon-wide default log driver ([853e5be](https://github.com/dryvist/ansible-proxmox-apps/commit/853e5be7cb3c6a7b3ad5d32a649b4ccdb91c7708))
* **e2e:** classify TCP port-check failures by fault type ([855d8fe](https://github.com/dryvist/ansible-proxmox-apps/commit/855d8fe26346ca7244e49eaa0e3a34829b34d5fa))
* **e2e:** classify TCP port-check failures by fault type ([4d07859](https://github.com/dryvist/ansible-proxmox-apps/commit/4d078598509af98cd5da726c79043ab699ca6792))
* **github_runner:** block on the first Molecule image build ([2c3f9ee](https://github.com/dryvist/ansible-proxmox-apps/commit/2c3f9eef3e466137bc80d86894f076af935ec981))
* **github_runner:** block on the first Molecule image build ([0b3d7db](https://github.com/dryvist/ansible-proxmox-apps/commit/0b3d7db78e18c78afebf44823c3026265c651390))
* **github_runner:** discover github-runner@N units via systemctl ([#1984](https://github.com/dryvist/ansible-proxmox-apps/issues/1984)) ([33a7b2b](https://github.com/dryvist/ansible-proxmox-apps/commit/33a7b2b34ab4a7013866b6900fc6bb3a1d36877f))
* **github_runner:** gate the runner play on a per-host enable flag ([acc91a1](https://github.com/dryvist/ansible-proxmox-apps/commit/acc91a17f4f40329887d7f4fde8c0836019598fe))
* **github_runner:** restore runner replica counts ([1d72b4c](https://github.com/dryvist/ansible-proxmox-apps/commit/1d72b4cfc6351c7f93fb45fc1df8b3c4b3227f30))
* **github_runner:** review slots must not carry the proxmox label ([b06f2a7](https://github.com/dryvist/ansible-proxmox-apps/commit/b06f2a75f14e2dcb8c35f452522e1c36084295d5))
* **github_runner:** review slots must not carry the proxmox label ([7f68c73](https://github.com/dryvist/ansible-proxmox-apps/commit/7f68c738937d961c3bcc84a9dbf90ba79a0b6788))
* **github_runner:** ship container stdout/stderr to the host journal ([ecce426](https://github.com/dryvist/ansible-proxmox-apps/commit/ecce42667627d6ed1805904140e8efe809a19846))
* **github_runner:** ship container stdout/stderr to the host journal ([ed7dd29](https://github.com/dryvist/ansible-proxmox-apps/commit/ed7dd2971062dd389704c590d93a1277bbbebd3b))
* **github_runner:** ship runner _diag logs to the syslog pipeline ([#1939](https://github.com/dryvist/ansible-proxmox-apps/issues/1939)) ([13b119d](https://github.com/dryvist/ansible-proxmox-apps/commit/13b119d8b82f6aa3e27fc9131082c353f5d89493))
* **github_runner:** skip the Molecule image build on 0-replica hosts, set docker daemon DNS ([#1990](https://github.com/dryvist/ansible-proxmox-apps/issues/1990)) ([e2a56e1](https://github.com/dryvist/ansible-proxmox-apps/commit/e2a56e1f92eab14da77a7a48879bd11bcbd9777f))
* **github_runner:** surface the Molecule image build's own journal on failure ([a206c46](https://github.com/dryvist/ansible-proxmox-apps/commit/a206c46a4c7373b24282148a4a422f9bd92f3190))
* **github_runner:** un-drain docker-host-540 runner pool ([7cdfa8d](https://github.com/dryvist/ansible-proxmox-apps/commit/7cdfa8dd5f269c3517a3f9e0efc1aba4639f8d64))
* **github_runner:** update host_vars ([#1992](https://github.com/dryvist/ansible-proxmox-apps/issues/1992)) ([e359b6b](https://github.com/dryvist/ansible-proxmox-apps/commit/e359b6bfd6ec21f4541f65eccbbd7b497f43cf41))
* **github-runner:** stop runner replicas on the execution-plane host ([2f68df1](https://github.com/dryvist/ansible-proxmox-apps/commit/2f68df1a9ecf52f6e2889ab5253f64840f68175a))
* **github-runner:** support tearing down a runner pool via replicas=0 ([fd29e5a](https://github.com/dryvist/ansible-proxmox-apps/commit/fd29e5a420e0cec2cf5dcc97585c213d14a1030a))
* **github-runner:** treat the per-container memory limit as a cap ([e1dbf12](https://github.com/dryvist/ansible-proxmox-apps/commit/e1dbf12f6ace1f79a64d6809beadcacf00fae3b3))
* **grafana_stack:** mount provisioning/alerting into the container ([fcb6a23](https://github.com/dryvist/ansible-proxmox-apps/commit/fcb6a23937d7d09620f6072619061f6f66cebdc6))
* **grafana_stack:** mount provisioning/alerting into the container ([e29d16d](https://github.com/dryvist/ansible-proxmox-apps/commit/e29d16db7e2e608863a9de9107950ce3a4ad8269))
* **grafana:** handle whole-second lastEvaluation timestamps ([9f5523f](https://github.com/dryvist/ansible-proxmox-apps/commit/9f5523fe57997e194259379d15778439c8d08a37))
* **grafana:** handle whole-second lastEvaluation timestamps in rule freshness check ([8341c37](https://github.com/dryvist/ansible-proxmox-apps/commit/8341c377579c08507a16ff828a8e8cf08673e312))
* **grafana:** repair context-bloat groupby and add harness token split ([a031c24](https://github.com/dryvist/ansible-proxmox-apps/commit/a031c242b4884a267fbd7f48664d044d91bf1fe5))
* **grafana:** repair context-bloat groupby and add harness token split ([0100d81](https://github.com/dryvist/ansible-proxmox-apps/commit/0100d81a8fd794ce41a5875070d53a0a81aeac81))
* **inventory:** add missing llm_vllm_group syslog route ([c94e498](https://github.com/dryvist/ansible-proxmox-apps/commit/c94e49890f0623329dd08ff15033061c3d9b332a))
* **inventory:** define github_exporter_web_address where prometheus_group can see it ([01b9f32](https://github.com/dryvist/ansible-proxmox-apps/commit/01b9f32e78be8548741968545c74b5771e46da6c))
* **inventory:** define github_exporter_web_address where prometheus_group can see it ([75d09cf](https://github.com/dryvist/ansible-proxmox-apps/commit/75d09cf5ab6cd8e889a1535f571653de00a55fe4))
* **inventory:** restore syslog program route for llm_vllm_group ([d430c3b](https://github.com/dryvist/ansible-proxmox-apps/commit/d430c3bf7387124285f99ddfdeeadf03ba6fc35b))
* **logging:** extend log-forwarding host selector ([6f19a41](https://github.com/dryvist/ansible-proxmox-apps/commit/6f19a412834afa465ba7e11509d1c408dd4a5977))
* **molecule:** dump the journal when a PBS service fails to start ([f46dbce](https://github.com/dryvist/ansible-proxmox-apps/commit/f46dbceb70da719bd0030b8ec05385a52b48de56))
* **molecule:** dump the journal when a PBS service fails to start ([876c1e7](https://github.com/dryvist/ansible-proxmox-apps/commit/876c1e79c0b7eb8d74e6e2f3f8faef6eee186b83))
* **molecule:** give the github_runner_arc scenario the shared prepare ([6c7fb8c](https://github.com/dryvist/ansible-proxmox-apps/commit/6c7fb8caae0069595e6e8d2fb7f64204f93774c8))
* **molecule:** keep https repositories off the apt cache ([#1983](https://github.com/dryvist/ansible-proxmox-apps/issues/1983)) ([02bf066](https://github.com/dryvist/ansible-proxmox-apps/commit/02bf066ac1ba50621bfa6823c3d2bc7d36cca28d))
* **molecule:** make the github_runner_arc scenario runnable ([0bd4df2](https://github.com/dryvist/ansible-proxmox-apps/commit/0bd4df2d9f97e12e317b94c7b9f38641b63414c7))
* **molecule:** run the github_runner_arc scenario container like the others ([97a3e38](https://github.com/dryvist/ansible-proxmox-apps/commit/97a3e38269e4612ff15a9939a053b04b3e5b42a1))
* **object_storage:** correct nested item path for the pointer-version assert ([#2024](https://github.com/dryvist/ansible-proxmox-apps/issues/2024)) ([69f7922](https://github.com/dryvist/ansible-proxmox-apps/commit/69f7922861f6c4fc799a15686be71f2f8165f565))
* **openbao:** converge-domain AppRole secret_ids no longer expire ([#1963](https://github.com/dryvist/ansible-proxmox-apps/issues/1963)) ([d168c21](https://github.com/dryvist/ansible-proxmox-apps/commit/d168c21e3a62a8546a757571cf6a6e2dc9b01aa3))
* **openbao:** pass item explicitly into nested RBAC policy template renders ([858d40f](https://github.com/dryvist/ansible-proxmox-apps/commit/858d40fe13ccac0c92dbfe0d08c9f59aa1ce018f))
* **openbao:** pass item explicitly into nested RBAC policy template renders ([fe7b46a](https://github.com/dryvist/ansible-proxmox-apps/commit/fe7b46ab80c5b4eb7e00211c581182c51217c772))
* **openbao:** reload plugin backends on a same-version binary rewrite ([#1997](https://github.com/dryvist/ansible-proxmox-apps/issues/1997)) ([199a59d](https://github.com/dryvist/ansible-proxmox-apps/commit/199a59dd12dd4396e1f26faf6d1cad0d3b8ca406))
* **openbao:** rename open-llm's promoted vikunja field to VIKUNJA_API_TOKEN ([#2021](https://github.com/dryvist/ansible-proxmox-apps/issues/2021)) ([60bdbe5](https://github.com/dryvist/ansible-proxmox-apps/commit/60bdbe5e58ec174b431ddbd3e3f96eac923a599a))
* **openbao:** split rbac-policies to clear the per-file token budget ([cbbd38e](https://github.com/dryvist/ansible-proxmox-apps/commit/cbbd38e5323981bd91082faf09cfca62699f0657))
* **openbao:** stop treating a CIDR-refused probe as a dead secret_id ([#2023](https://github.com/dryvist/ansible-proxmox-apps/issues/2023)) ([deb954e](https://github.com/dryvist/ansible-proxmox-apps/commit/deb954e91438c66cbbd01796f29e4d467d466cc3))
* **openbao:** trim app-secrets comment under the token-limit gate ([57bc4c5](https://github.com/dryvist/ansible-proxmox-apps/commit/57bc4c5bc9e4edd72bc8daabbb48157aac4b9fc4))
* **openbao:** uppercase open-llm's promoted KV field names ([4810c52](https://github.com/dryvist/ansible-proxmox-apps/commit/4810c5266f2e4559fa8b78ff5093f25834206cc7))
* **playbooks:** address the registry mirror and apt cache under the estate domain ([9e0aa6b](https://github.com/dryvist/ansible-proxmox-apps/commit/9e0aa6bbaf077771133b313a28244c493081a4c9))
* **playbooks:** drop in a systemd-resolved config for docker VMs ([0d1f6cd](https://github.com/dryvist/ansible-proxmox-apps/commit/0d1f6cdd45f8476fc6268dceffbfe0d35e76eec8))
* **playbooks:** manage the per-link resolver override via netplan ([8fc30f6](https://github.com/dryvist/ansible-proxmox-apps/commit/8fc30f67bc9df75f9afc5b69b64da2a690147af2))
* **playbooks:** render daemon.json content with a real trailing newline ([6c575a3](https://github.com/dryvist/ansible-proxmox-apps/commit/6c575a3c99af822e0a4c38eb42134a051a760984))
* **playbooks:** sort the resolver override before the cloud-init file ([e31c4d1](https://github.com/dryvist/ansible-proxmox-apps/commit/e31c4d1c5d217bcc8a572c2011d06fe3bc821b51))
* **playbooks:** split the Docker daemon play into its own site file ([e7ba84f](https://github.com/dryvist/ansible-proxmox-apps/commit/e7ba84fc018ea2b07475fc987eb8bd61f7474759))
* **playbooks:** split the Docker daemon play into its own site file ([96a887e](https://github.com/dryvist/ansible-proxmox-apps/commit/96a887e99607ef121cc909fcbe58586ce02d2cf3))
* **playbooks:** use the truthy test in the DNS servers filter chain ([da1df92](https://github.com/dryvist/ansible-proxmox-apps/commit/da1df92caee8009dcfe916f4b851db1ed4af98e9))
* prefix both if: conditions with `!cancelled() &&`. ([75fec76](https://github.com/dryvist/ansible-proxmox-apps/commit/75fec7649d756c561d3c786cc1a79d7904239a57))
* **prometheus_stack:** drop qwen3-coder-30b from the llama-swap scrape list ([3d69427](https://github.com/dryvist/ansible-proxmox-apps/commit/3d694272352604fbbb158a639e5e86fa285c10df))
* **prometheus_stack:** recreate the stack on config changes, not a hot reload ([#2022](https://github.com/dryvist/ansible-proxmox-apps/issues/2022)) ([ee460db](https://github.com/dryvist/ansible-proxmox-apps/commit/ee460dbc1e5ebcef5b9484e8665a62840c77c34d))
* **prometheus:** derive router scrape targets from the inventory group ([f4c110f](https://github.com/dryvist/ansible-proxmox-apps/commit/f4c110f6c6dc04f2a5da2c1fb70a1f51ce6044d3))
* **prometheus:** derive router scrape targets from the inventory group ([72b93aa](https://github.com/dryvist/ansible-proxmox-apps/commit/72b93aad38a52401e0857a52407daaab8dc0951f))
* **roles:** never skip the first apt update on a bare image ([f62ea86](https://github.com/dryvist/ansible-proxmox-apps/commit/f62ea8606624f5a7bdb4e47c14b50302a9bd6211))
* **roles:** never skip the first apt update on a bare image ([a019723](https://github.com/dryvist/ansible-proxmox-apps/commit/a0197236660983b116ab6d97faf523a83a3bf309))
* **site:** raise converge wall-clock cap default to 3600s ([7ee1534](https://github.com/dryvist/ansible-proxmox-apps/commit/7ee15341159343992bedf6299a5487aa69c52c7c))
* **site:** raise the converge wall-clock cap default to 3600s ([b04d1b4](https://github.com/dryvist/ansible-proxmox-apps/commit/b04d1b49289ecd3b78e6122a62e5a23842e7dbe7))
* **status_stack:** pin uptime-kuma by version var so one Renovate manager owns it ([4522365](https://github.com/dryvist/ansible-proxmox-apps/commit/452236553cafdf45f22e0c9b7c1b14f9fbf084e9))
* **status_stack:** pin uptime-kuma by version var so one Renovate manager owns it ([211b95c](https://github.com/dryvist/ansible-proxmox-apps/commit/211b95cc7f6f4ffbb54f83efc7e112c33cd7acc7))
* **syslog:** forward docker-host-540 (github_runner fleet) to the syslog pipeline ([4ab3e04](https://github.com/dryvist/ansible-proxmox-apps/commit/4ab3e04dd45085de0bdadeeb633bc06681287aaa))
* **tests:** split the plane-hosts check into its own task file ([7d2dc64](https://github.com/dryvist/ansible-proxmox-apps/commit/7d2dc64592cb6b2c8b74859e497177062bcb2fef))
* **traefik:** honor a route's own response_header_timeout ([d8e4ba8](https://github.com/dryvist/ansible-proxmox-apps/commit/d8e4ba8ba3d382f249df6daecdf5314982edf6d9))
* **traefik:** honor a route's own response_header_timeout ([82132bd](https://github.com/dryvist/ansible-proxmox-apps/commit/82132bd29f3ad51ca123ed2260cc7b68c49f288b))
* **traefik:** the openbao probe cadence comes from the ingress row ([07e27df](https://github.com/dryvist/ansible-proxmox-apps/commit/07e27df760243d62fa98f16a0ba93bfebb9b7de4))
* **traefik:** the openbao probe cadence comes from the ingress row ([a952b4e](https://github.com/dryvist/ansible-proxmox-apps/commit/a952b4e3bc76bb44d51312ad2817a53efbefa092))
* **zammad:** use a dedicated router key ([#1994](https://github.com/dryvist/ansible-proxmox-apps/issues/1994)) ([f3842fa](https://github.com/dryvist/ansible-proxmox-apps/commit/f3842fad0cb03faa8cc5e4b54302fd8a8c374348))


### Performance

* **openbao:** move remaining read loops to the controller ([4901d14](https://github.com/dryvist/ansible-proxmox-apps/commit/4901d146a7250b0d02121d20a12480977d4cedae))
* **openbao:** move remaining read loops to the controller ([f1fe231](https://github.com/dryvist/ansible-proxmox-apps/commit/f1fe231f46460946e1065cf95a6d93442f53761f))

## [4.39.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.39.0...v4.39.1) (2026-09-19)


### Bug Fixes

* **ci:** revive the e2e suite with OpenBao-rendered inputs and one matrix job ([#1906](https://github.com/dryvist/ansible-proxmox-apps/issues/1906)) ([22fdd57](https://github.com/dryvist/ansible-proxmox-apps/commit/22fdd5783a94cac4da87873f7eed581a24b0a395))
* **cribl_stream:** prove the OTLP listener instead of inferring it from config ([9d1c477](https://github.com/dryvist/ansible-proxmox-apps/commit/9d1c477e40377a03ee9fa1622c61de8c80cc6512))
* **github_runner:** never let the e2e env file gate the runner fleet ([#1908](https://github.com/dryvist/ansible-proxmox-apps/issues/1908)) ([737d92c](https://github.com/dryvist/ansible-proxmox-apps/commit/737d92c054a8e541a159e1675f0c1713b7a9deac))
* **openbao:** make the bao CLI routing switch a role default, not a fact ([#1907](https://github.com/dryvist/ansible-proxmox-apps/issues/1907)) ([ff1c316](https://github.com/dryvist/ansible-proxmox-apps/commit/ff1c3167e22d6b1b7651b324ddd70b49c3e5aa8a))
* **openbao:** resolve the existing TOTP method by the field the API returns ([#1913](https://github.com/dryvist/ansible-proxmox-apps/issues/1913)) ([980f887](https://github.com/dryvist/ansible-proxmox-apps/commit/980f88781f33ccb7baca515c157810c4cdd819e7))
* **openbao:** seed the claude-code router key under apps ([4b491fa](https://github.com/dryvist/ansible-proxmox-apps/commit/4b491fa0b26f0c019409ec1672767d70a07838fc))
* **openbao:** validate rsyslog once, after every drop-in writer has run ([#1917](https://github.com/dryvist/ansible-proxmox-apps/issues/1917)) ([22901cf](https://github.com/dryvist/ansible-proxmox-apps/commit/22901cf8b34122ff509d249e2ef3650ec346b7bf))


### Performance

* **converge:** cap wall clock at 20 minutes and run openbao reads on the controller ([#1904](https://github.com/dryvist/ansible-proxmox-apps/issues/1904)) ([5c0bdde](https://github.com/dryvist/ansible-proxmox-apps/commit/5c0bdded12f4d0fce52bbc44896041819bbd0061))

## [4.39.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.38.0...v4.39.0) (2026-09-18)


### Features

* **authelia:** exempt the metrics store ingest paths from the forward-auth gate ([#1899](https://github.com/dryvist/ansible-proxmox-apps/issues/1899)) ([5957bb4](https://github.com/dryvist/ansible-proxmox-apps/commit/5957bb4f7ebac3dc3ef80cd7b1c7f2e4cd8f13de))

## [4.38.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.37.0...v4.38.0) (2026-09-18)


### Features

* **grafana:** adopt upstream Claude Code and LiteLLM dashboards ([#1894](https://github.com/dryvist/ansible-proxmox-apps/issues/1894)) ([b6e6737](https://github.com/dryvist/ansible-proxmox-apps/commit/b6e6737fcf44efc97fcdd7718cc17a08d71f08a8))
* **openbao:** set ai-public cidr class and secret_id bounds ([#1886](https://github.com/dryvist/ansible-proxmox-apps/issues/1886)) ([bb9e106](https://github.com/dryvist/ansible-proxmox-apps/commit/bb9e1065cdc0ca945e792b967dba35ce02c564e4))


### Bug Fixes

* **openbao_secrets:** engine_mount_point AttributeError on ansible-core 2.21 ([#1895](https://github.com/dryvist/ansible-proxmox-apps/issues/1895)) ([6d34639](https://github.com/dryvist/ansible-proxmox-apps/commit/6d346399822f513e6b6d8b1474d8bb4fb0ecfe08))
* **openbao:** define openbao_write_addr in the exempt-tag test fixture ([#1890](https://github.com/dryvist/ansible-proxmox-apps/issues/1890)) ([9764ead](https://github.com/dryvist/ansible-proxmox-apps/commit/9764ead3f0d58adb1c9871bc513fee3e15f4e0fc))
* **openbao:** non-expiring secret_ids for the standing ambient AppRoles ([#1885](https://github.com/dryvist/ansible-proxmox-apps/issues/1885)) ([f55a5ab](https://github.com/dryvist/ansible-proxmox-apps/commit/f55a5ab3f452d57254d3c794eb0933ede38b6f14))
* **openbao:** send provisioning writes to the Raft leader ([293f0e3](https://github.com/dryvist/ansible-proxmox-apps/commit/293f0e3745caa310f0f85ece075ae5a1ce0f9b97))
* **postgres:** replace removed postgresql_set with postgresql_alter_system ([#1889](https://github.com/dryvist/ansible-proxmox-apps/issues/1889)) ([6d77658](https://github.com/dryvist/ansible-proxmox-apps/commit/6d77658d5a59f3ae464760c25fc7dca812a7fa54))

## [4.37.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.36.0...v4.37.0) (2026-09-13)


### Features

* **cribl_stream:** route llm_router's ai log port as syslog ([#1874](https://github.com/dryvist/ansible-proxmox-apps/issues/1874)) ([df8f099](https://github.com/dryvist/ansible-proxmox-apps/commit/df8f09971216b7c194a99bd0a9c7c1073f3cfa72))
* **deadman:** report to Gatus external endpoints and Healthchecks by slug ([#1856](https://github.com/dryvist/ansible-proxmox-apps/issues/1856)) ([699d3ff](https://github.com/dryvist/ansible-proxmox-apps/commit/699d3fff21c13491aa4d32906d03856e8bc402ef))
* **github_runner:** assert Docker data filesystem headroom at converge time ([#1875](https://github.com/dryvist/ansible-proxmox-apps/issues/1875)) ([989d50f](https://github.com/dryvist/ansible-proxmox-apps/commit/989d50f0cc91f102670b027cdc89d297905340c7))
* **grafana_stack:** file-provisioned unified alerting (ntfy contact point, policy, 5 rules) ([#1852](https://github.com/dryvist/ansible-proxmox-apps/issues/1852)) ([5e07c77](https://github.com/dryvist/ansible-proxmox-apps/commit/5e07c77f912c1b95af8bf90daab1bf7cc826a36d))
* **healthchecks_docker:** replace the dead email channel with native ntfy ([#1849](https://github.com/dryvist/ansible-proxmox-apps/issues/1849)) ([c623692](https://github.com/dryvist/ansible-proxmox-apps/commit/c6236923175bdd7c0627637f2525abb4df7c6f60))
* **metrics:** guest-level node_exporter, cAdvisor, PVE API exporter ([#1859](https://github.com/dryvist/ansible-proxmox-apps/issues/1859)) ([fa4ec46](https://github.com/dryvist/ansible-proxmox-apps/commit/fa4ec469a03652c6328dc45884d9c6c1a584bef3))
* **nautobot:** run the drift report as a playbook through the run wrapper ([#1851](https://github.com/dryvist/ansible-proxmox-apps/issues/1851)) ([9a1feec](https://github.com/dryvist/ansible-proxmox-apps/commit/9a1feecf74213ad15b2ee7a713678a624eb5468d))
* **ntfy_docker:** add four hermes Slack fan-out routes ([#1863](https://github.com/dryvist/ansible-proxmox-apps/issues/1863)) ([368b31a](https://github.com/dryvist/ansible-proxmox-apps/commit/368b31ae258a6ec6eb169a14e13113dfe0cb80f0))
* **ntfy:** add reusable OnFailure=ntfy-unit-failure@%n.service hook ([#1855](https://github.com/dryvist/ansible-proxmox-apps/issues/1855)) ([5218e0f](https://github.com/dryvist/ansible-proxmox-apps/commit/5218e0fca9d347ed01e2b96b4f39a05bd06bdf5a))
* **ntfy:** alert hub with Slack fan-out and Zammad subscriber ([#1842](https://github.com/dryvist/ansible-proxmox-apps/issues/1842)) ([71cb831](https://github.com/dryvist/ansible-proxmox-apps/commit/71cb831e868f2e9d0e910b6cbbeff0b3568b756c))
* **openbao:** add a workstation-only converge identity for the OpenBao-node play ([#1862](https://github.com/dryvist/ansible-proxmox-apps/issues/1862)) ([81225f7](https://github.com/dryvist/ansible-proxmox-apps/commit/81225f711a52ef6e2d51e8ab1af2d6bd6f317974))
* **openbao:** add github-repo-create tier ([1a0167e](https://github.com/dryvist/ansible-proxmox-apps/commit/1a0167e4da8b1a98db52c73f1fe0299871d37963))
* **openbao:** generate router keys for eight new apps ([#1867](https://github.com/dryvist/ansible-proxmox-apps/issues/1867)) ([e4290b7](https://github.com/dryvist/ansible-proxmox-apps/commit/e4290b72729124d387c8a40f404e63743c7bdc60))
* **service_deadman:** add an off-site free-tier deadman + ntfy liveness check ([#1866](https://github.com/dryvist/ansible-proxmox-apps/issues/1866)) ([44b562c](https://github.com/dryvist/ansible-proxmox-apps/commit/44b562c1bd3453313042edb9ccaac871b84c11d1))
* **status_stack:** monitor_targets generator feeding Gatus + AutoKuma ([#1848](https://github.com/dryvist/ansible-proxmox-apps/issues/1848)) ([535b694](https://github.com/dryvist/ansible-proxmox-apps/commit/535b6944db05f1c677f8b3c6d4055d93f864e247))


### Bug Fixes

* **baseline:** pin fuse-overlayfs only on LXC guests, keep Docker started ([#1879](https://github.com/dryvist/ansible-proxmox-apps/issues/1879)) ([f86b314](https://github.com/dryvist/ansible-proxmox-apps/commit/f86b314038d1e29b7383103103f5c76fd2475a37))
* **docker_engine:** never pin a storage driver on a virtual machine ([#1880](https://github.com/dryvist/ansible-proxmox-apps/issues/1880)) ([eb8c8ff](https://github.com/dryvist/ansible-proxmox-apps/commit/eb8c8ff3677b4d6e996d0893af2b2bb8fc35b06d))
* **nautobot:** run the drift playbook without privilege escalation ([#1873](https://github.com/dryvist/ansible-proxmox-apps/issues/1873)) ([730aad7](https://github.com/dryvist/ansible-proxmox-apps/commit/730aad759b6af7c9ce44ffcd922ec5234b8b9b08))
* **openbao_secrets:** declare apps/pve-exporter optional ([#1878](https://github.com/dryvist/ansible-proxmox-apps/issues/1878)) ([22b5ebe](https://github.com/dryvist/ansible-proxmox-apps/commit/22b5ebe8f7d4fba3e67db8f02459769c5b6ba78f))
* **openbao:** admin and write-realm AppRoles accept the workstation ([#1854](https://github.com/dryvist/ansible-proxmox-apps/issues/1854)) ([0f3fa38](https://github.com/dryvist/ansible-proxmox-apps/commit/0f3fa38db2707a55aeb44528b60403c02216f790))
* **openbao:** bind github-repo-create to the workstation class ([#1869](https://github.com/dryvist/ansible-proxmox-apps/issues/1869)) ([7043023](https://github.com/dryvist/ansible-proxmox-apps/commit/7043023a723d5de44e78904abc1892ed46c7a141))
* **openbao:** bind the GitHub write realm to the workstation class ([#1858](https://github.com/dryvist/ansible-proxmox-apps/issues/1858)) ([748de2f](https://github.com/dryvist/ansible-proxmox-apps/commit/748de2f6260c73d60427d450eb48b0b4ea7b02dc))
* **openbao:** gate the KV-mounts init step behind reconcile mode ([#1865](https://github.com/dryvist/ansible-proxmox-apps/issues/1865)) ([1c36a72](https://github.com/dryvist/ansible-proxmox-apps/commit/1c36a7236af4655bf1a106665c681d8492b6def2))
* **openbao:** generate router virtual keys in the format the router accepts ([#1857](https://github.com/dryvist/ansible-proxmox-apps/issues/1857)) ([124e706](https://github.com/dryvist/ansible-proxmox-apps/commit/124e706aaebcfbcba58f9b02c66d98c4cf5135b4))
* **openbao:** guard secret-age rsyslog drop-in against duplicate imfile load ([#1877](https://github.com/dryvist/ansible-proxmox-apps/issues/1877)) ([34186ab](https://github.com/dryvist/ansible-proxmox-apps/commit/34186ab3636c73064aa77d9f9dfe3bbed1d8ec81))
* **openbao:** reclassify slack approles for workstation CIDR access ([#1864](https://github.com/dryvist/ansible-proxmox-apps/issues/1864)) ([a0b21f1](https://github.com/dryvist/ansible-proxmox-apps/commit/a0b21f12aae9464fe8a6da255b9a21f923f3b144))
* **openbao:** tune the approle mount login lockout for shared aliases ([#1872](https://github.com/dryvist/ansible-proxmox-apps/issues/1872)) ([afc5203](https://github.com/dryvist/ansible-proxmox-apps/commit/afc520366303eac2f433c92904a3491688b93f29))
* **openbao:** unbound redemption count on the workstation GitHub AppRoles ([#1871](https://github.com/dryvist/ansible-proxmox-apps/issues/1871)) ([c39e137](https://github.com/dryvist/ansible-proxmox-apps/commit/c39e137ab97eb6f94878e969bb5da8b36e80eae3))
* **service_deadman:** reach bao_monitoring_secrets on every target host ([#1868](https://github.com/dryvist/ansible-proxmox-apps/issues/1868)) ([7f416a3](https://github.com/dryvist/ansible-proxmox-apps/commit/7f416a34140ebbed7195d960dd0329234fed722e))

## [4.36.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.35.0...v4.36.0) (2026-09-12)


### Features

* **mcp_gateway:** add MCP gateway role and OpenBao secret wiring ([0f81a2b](https://github.com/dryvist/ansible-proxmox-apps/commit/0f81a2b8d866b184aac00bb6fa0300c850f0858e))
* **openbao:** add approle-audit read-only policy for auth/approle/role ([c991dc2](https://github.com/dryvist/ansible-proxmox-apps/commit/c991dc223b6449b3a009c57978bdaf7d711963ec))
* **openbao:** add read-only approle-audit policy ([9908724](https://github.com/dryvist/ansible-proxmox-apps/commit/990872420d5fd911be29dea1c1b5f43ac954edd8))
* **openbao:** set approle-audit CIDR class to machine_or_workstation ([8163d07](https://github.com/dryvist/ansible-proxmox-apps/commit/8163d076ebf2b31eee0da475314447856aeaae94))
* **runner:** authenticate as the execution plane's own identity when its credential is present ([8f24a0a](https://github.com/dryvist/ansible-proxmox-apps/commit/8f24a0a64f25276dc37624838b132faf94d8ce8b))
* **runner:** authenticate as the execution plane's own identity when its credential is present ([c7dadbd](https://github.com/dryvist/ansible-proxmox-apps/commit/c7dadbdf728824d44e2414aa588e6c3b5e05d6ba))
* **runner:** fall back when the semaphore AppRole login is refused ([#1846](https://github.com/dryvist/ansible-proxmox-apps/issues/1846)) ([5091aa8](https://github.com/dryvist/ansible-proxmox-apps/commit/5091aa814b5ac2357e76369c641378866de4390f))
* **service_deadman:** ping an Uptime Kuma push monitor per keystone ([#1845](https://github.com/dryvist/ansible-proxmox-apps/issues/1845)) ([09151e3](https://github.com/dryvist/ansible-proxmox-apps/commit/09151e34a6b90e0f480f35c7c0796f7a9d3af379))


### Bug Fixes

* **grafana:** migrate Cribl dashboards from rate() to sum_over_time() for gauge metrics ([4457d3d](https://github.com/dryvist/ansible-proxmox-apps/commit/4457d3d4487314bbf3cbd7662c971151f694d373))
* **openbao:** filter ai-orchestrator GitHub grants by tier ([#1834](https://github.com/dryvist/ansible-proxmox-apps/issues/1834)) ([407b7fe](https://github.com/dryvist/ansible-proxmox-apps/commit/407b7fe197203b4b050f59fa1532840fd307a54f))
* **openbao:** reconcile RBAC before tagging rotation-exempt paths ([#1844](https://github.com/dryvist/ansible-proxmox-apps/issues/1844)) ([cb620ab](https://github.com/dryvist/ansible-proxmox-apps/commit/cb620ab60ff5334512f50def6dbff12dbb3e3305))
* **openbao:** refuse to write an empty rendered RBAC policy ([#1831](https://github.com/dryvist/ansible-proxmox-apps/issues/1831)) ([655f8ff](https://github.com/dryvist/ansible-proxmox-apps/commit/655f8ff4eefc1aeab34271a258ef54a27be06932))
* **ssh_ca_trust:** trust the execution plane's principal on VMs ([#1843](https://github.com/dryvist/ansible-proxmox-apps/issues/1843)) ([2df958a](https://github.com/dryvist/ansible-proxmox-apps/commit/2df958a1d60aa0deacf67ccdb1855a2b33512c16))

## [4.35.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.34.1...v4.35.0) (2026-09-12)


### Features

* **openbao:** add daily secret-age auditor timer ([#1821](https://github.com/dryvist/ansible-proxmox-apps/issues/1821)) ([38b5f06](https://github.com/dryvist/ansible-proxmox-apps/commit/38b5f060fe862723532306559e48208a9d8ce032))
* **openbao:** add opencode to the ai-api-key provider set ([#1828](https://github.com/dryvist/ansible-proxmox-apps/issues/1828)) ([b81e523](https://github.com/dryvist/ansible-proxmox-apps/commit/b81e523b6d9ebf786c829945b24633367be27383))
* **openbao:** generalize slack rotator into an openbao_rotators table, add splunk-mcp ([#1820](https://github.com/dryvist/ansible-proxmox-apps/issues/1820)) ([0433936](https://github.com/dryvist/ansible-proxmox-apps/commit/0433936c87dadf21f578ddc0f47678e743f0438f))
* **openbao:** generate a github-actions router key ([#1825](https://github.com/dryvist/ansible-proxmox-apps/issues/1825)) ([00d68dd](https://github.com/dryvist/ansible-proxmox-apps/commit/00d68ddbb0e277f116cfe96d32c8571972f4a536))
* **prometheus_stack:** scrape the LLM router's metrics with a generated per-scraper key ([#1823](https://github.com/dryvist/ansible-proxmox-apps/issues/1823)) ([0d14f97](https://github.com/dryvist/ansible-proxmox-apps/commit/0d14f97cfcdf86d572524fc18d4477e64768b310))
* **rotate-key:** add canonical on-demand secret rotation playbook ([#1819](https://github.com/dryvist/ansible-proxmox-apps/issues/1819)) ([9acd4ed](https://github.com/dryvist/ansible-proxmox-apps/commit/9acd4ed1db7ee22f16747a6f4e7e7cc2d3839215))
* **zammad:** seed stale-new job, first-response SLA, and pending-close overview ([#1822](https://github.com/dryvist/ansible-proxmox-apps/issues/1822)) ([7e4781c](https://github.com/dryvist/ansible-proxmox-apps/commit/7e4781cda10c4ee1d3f761733eee0d25022482a6))


### Bug Fixes

* **homarr:** build the seerr URL from the ingress subdomain; retire the public AppRole ([#1824](https://github.com/dryvist/ansible-proxmox-apps/issues/1824)) ([de118a1](https://github.com/dryvist/ansible-proxmox-apps/commit/de118a11284e2aabbef8907495ba0a50e17e5bc8))

## [4.34.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.34.0...v4.34.1) (2026-09-11)


### Bug Fixes

* stop the post-merge sweep skipping behind a green board ([58d1206](https://github.com/dryvist/ansible-proxmox-apps/commit/58d1206e1b46b3bd0f0a5b6893aa993047ecf5a0))

## [4.34.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.33.1...v4.34.0) (2026-09-11)


### Features

* **authelia,dashboards:** LiteLLM OIDC client + ingress url_path on board links ([9181080](https://github.com/dryvist/ansible-proxmox-apps/commit/9181080fa4ce50f6f6c79f3ff83d67de31d3181f))

## [4.33.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.33.0...v4.33.1) (2026-09-11)


### Bug Fixes

* **run-ansible:** absent reconcile credential is a notice, not a refusal ([587a00e](https://github.com/dryvist/ansible-proxmox-apps/commit/587a00e130952847a9ab5945d6ef8424716c12c6))
* **run-ansible:** absent reconcile credential is a notice, not a refusal ([a9f5b03](https://github.com/dryvist/ansible-proxmox-apps/commit/a9f5b035ddf311cfe2b5a5c2a8a0c8befa4e1c19))
* **run-ansible:** let the store role obtain its own reconcile token ([d73d74e](https://github.com/dryvist/ansible-proxmox-apps/commit/d73d74ec33870b5653cd419badcb399e29270d98))
* **run-ansible:** let the store role obtain its own reconcile token ([50ba2d3](https://github.com/dryvist/ansible-proxmox-apps/commit/50ba2d39bb740690ee8bf5197191184943d6c4c8))

## [4.33.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.32.0...v4.33.0) (2026-09-10)


### Features

* **openbao:** promote the task-tracker operator account into its app bucket ([#1794](https://github.com/dryvist/ansible-proxmox-apps/issues/1794)) ([29cea79](https://github.com/dryvist/ansible-proxmox-apps/commit/29cea792a1109826930f3f9a8da0e2cff6495cbf))


### Bug Fixes

* **openbao:** fail with the secrets-engine listing's exit code and stderr ([#1795](https://github.com/dryvist/ansible-proxmox-apps/issues/1795)) ([ac2ab9b](https://github.com/dryvist/ansible-proxmox-apps/commit/ac2ab9b81b1cbbf5c5eb7ae91ebf5157678262f4))
* **openbao:** mint the reconcile token from the reconcile role ([#1800](https://github.com/dryvist/ansible-proxmox-apps/issues/1800)) ([c8aad98](https://github.com/dryvist/ansible-proxmox-apps/commit/c8aad982b3275b1fea78d4e002346dc55ae0dd37))

## [4.32.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.31.3...v4.32.0) (2026-09-09)


### Features

* **openbao:** accept a pre-issued token as the reconcile identity ([#1783](https://github.com/dryvist/ansible-proxmox-apps/issues/1783)) ([5c4f74e](https://github.com/dryvist/ansible-proxmox-apps/commit/5c4f74e60c88c4d97a2d32f4b0302cab72a71846))
* **openbao:** declare the four identities that existed only in the store ([#1788](https://github.com/dryvist/ansible-proxmox-apps/issues/1788)) ([aeaf111](https://github.com/dryvist/ansible-proxmox-apps/commit/aeaf1118a9ba6af732e01e4360037ad288054c22))
* **openbao:** let the execution plane be the reconcile identity ([#1785](https://github.com/dryvist/ansible-proxmox-apps/issues/1785)) ([846b162](https://github.com/dryvist/ansible-proxmox-apps/commit/846b162c2254e34ff578422692b1696794926e4a))

## [4.31.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.31.2...v4.31.3) (2026-09-09)


### Bug Fixes

* **apt:** retry the cache probe and record the fallback ([#1779](https://github.com/dryvist/ansible-proxmox-apps/issues/1779)) ([81a51ba](https://github.com/dryvist/ansible-proxmox-apps/commit/81a51ba93e72ae82224bd63a2a18887ef43c6aef))

## [4.31.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.31.1...v4.31.2) (2026-09-09)


### Bug Fixes

* **openbao:** attribute a refused AppRole login to its identity ([#1776](https://github.com/dryvist/ansible-proxmox-apps/issues/1776)) ([e0b0744](https://github.com/dryvist/ansible-proxmox-apps/commit/e0b07445fcd2208b7529237e9281c9907e65fe5c))
* **ssh_ca_trust:** wait for clock synchronization instead of sampling once ([#1778](https://github.com/dryvist/ansible-proxmox-apps/issues/1778)) ([f842b0f](https://github.com/dryvist/ansible-proxmox-apps/commit/f842b0f0be47c2ddb45e6c69d87ca31644a4533f))

## [4.31.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.31.0...v4.31.1) (2026-09-09)


### Bug Fixes

* **openbao:** declare the reconcile identity's class as plane-and-workstation ([#1772](https://github.com/dryvist/ansible-proxmox-apps/issues/1772)) ([99f60fe](https://github.com/dryvist/ansible-proxmox-apps/commit/99f60fef05b7194f99c0eeb694251c7c9823414b))

## [4.31.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.30.0...v4.31.0) (2026-09-09)


### Features

* **openbao:** fail when the store's provisioning host is absent from a run ([#1766](https://github.com/dryvist/ansible-proxmox-apps/issues/1766)) ([7fda51b](https://github.com/dryvist/ansible-proxmox-apps/commit/7fda51b726506b1b9ced5b6c66645ca23bfff754))
* **traefik:** bound backend forwarding timeouts on both transports ([#1768](https://github.com/dryvist/ansible-proxmox-apps/issues/1768)) ([49fd2b3](https://github.com/dryvist/ansible-proxmox-apps/commit/49fd2b3cfd6583c1bd693b7809006afbd900b2bc))


### Bug Fixes

* **inventory:** authenticate Docker VMs with the signed certificate ([#1762](https://github.com/dryvist/ansible-proxmox-apps/issues/1762)) ([b020af9](https://github.com/dryvist/ansible-proxmox-apps/commit/b020af9b6e5a1afbf85deb16e6887783e81808b8))
* **ntp:** step the clock and persist it to the RTC ([#1760](https://github.com/dryvist/ansible-proxmox-apps/issues/1760)) ([9a46adc](https://github.com/dryvist/ansible-proxmox-apps/commit/9a46adcff4a73713621babb965bf1a5954b23547))
* **openbao:** emit the voters count the quorum alert needs, and fail closed ([#1761](https://github.com/dryvist/ansible-proxmox-apps/issues/1761)) ([0730b64](https://github.com/dryvist/ansible-proxmox-apps/commit/0730b6483e0adf796a15bdb2cd51c4655951cc28))
* **technitium_dns:** never derive the primary into its own secondary list ([#1763](https://github.com/dryvist/ansible-proxmox-apps/issues/1763)) ([bbdcc11](https://github.com/dryvist/ansible-proxmox-apps/commit/bbdcc11c8c816de5862fb538d0c9c51c5b29f98e))

## [4.30.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.29.0...v4.30.0) (2026-09-08)


### Features

* **openbao:** fail the converge on an AppRole live but declared nowhere ([#1750](https://github.com/dryvist/ansible-proxmox-apps/issues/1750)) ([ca0b0d6](https://github.com/dryvist/ansible-proxmox-apps/commit/ca0b0d6a900e87a100ce8cdee50eecb8af1269e6))
* **openbao:** fail the converge on an AppRole with no source-address class ([#1747](https://github.com/dryvist/ansible-proxmox-apps/issues/1747)) ([ff62fd9](https://github.com/dryvist/ansible-proxmox-apps/commit/ff62fd9c29b9b6b127668bf6e12d7545b074d7fa))


### Bug Fixes

* **converge:** bring fan-out inside the plane's memory budget ([#1757](https://github.com/dryvist/ansible-proxmox-apps/issues/1757)) ([2d6af67](https://github.com/dryvist/ansible-proxmox-apps/commit/2d6af675e75303a772a773e54a8a94217eeb3416))
* **converge:** write the host-key pin where the LXC transport reads it ([#1755](https://github.com/dryvist/ansible-proxmox-apps/issues/1755)) ([49454c0](https://github.com/dryvist/ansible-proxmox-apps/commit/49454c0e4511ff5b8256eee11cb24e799c785b02))
* **github_runner:** declare the docker_engine dependency and assert the subdomain is non-empty ([#1751](https://github.com/dryvist/ansible-proxmox-apps/issues/1751)) ([4d67653](https://github.com/dryvist/ansible-proxmox-apps/commit/4d67653e278debaccbfd7ac9cb221b7d5a6e7211))
* **github_runner:** reclaim Docker data disk on a recurring schedule ([#1749](https://github.com/dryvist/ansible-proxmox-apps/issues/1749)) ([76c4133](https://github.com/dryvist/ansible-proxmox-apps/commit/76c4133608d88782b4dde3b2902ded2a72628180))
* **openbao:** bind flow-lock to a machine-or-workstation CIDR class ([#1748](https://github.com/dryvist/ansible-proxmox-apps/issues/1748)) ([1165bf3](https://github.com/dryvist/ansible-proxmox-apps/commit/1165bf3d03c79c601360ea82f2c159d35994da20))
* **openbao:** classify the platform deploy identity as workstation-held ([#1754](https://github.com/dryvist/ansible-proxmox-apps/issues/1754)) ([3f634b7](https://github.com/dryvist/ansible-proxmox-apps/commit/3f634b7d179ea2a28eb2ca8f5ecf9d0e18bf29db))
* **roles:** repair env-lookup guards that could never fire ([#1752](https://github.com/dryvist/ansible-proxmox-apps/issues/1752)) ([91a38f4](https://github.com/dryvist/ansible-proxmox-apps/commit/91a38f426bc5dbade7bd3dc79b8228323ac7c710))
* **roles:** state that a variable must be set, not where to store it ([#1753](https://github.com/dryvist/ansible-proxmox-apps/issues/1753)) ([84b00a6](https://github.com/dryvist/ansible-proxmox-apps/commit/84b00a6d7d8a7fbba725fe6d68f5eefebdfd145f))

## [4.29.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.28.0...v4.29.0) (2026-09-06)


### Features

* **cribl_stream:** send every Splunk destination through a post-processing pipeline ([85c7b03](https://github.com/dryvist/ansible-proxmox-apps/commit/85c7b031136bd57dc1ea30291f9293b1dd35faea))
* **cribl_stream:** send every Splunk destination through a post-processing pipeline ([ebe0a49](https://github.com/dryvist/ansible-proxmox-apps/commit/ebe0a490d57802a997453c886be6c4f15ad44258))
* **cribl:** fan OTLP traces out to Arize Phoenix and register its OIDC client ([#1701](https://github.com/dryvist/ansible-proxmox-apps/issues/1701)) ([4df0097](https://github.com/dryvist/ansible-proxmox-apps/commit/4df00977d95859cea24744ac26dccd6993279f7e))
* **github_runner:** mint registration tokens from OpenBao, not a static PAT ([#1722](https://github.com/dryvist/ansible-proxmox-apps/issues/1722)) ([a1bb24e](https://github.com/dryvist/ansible-proxmox-apps/commit/a1bb24ec23b97834dbf378cb4efa7cd615172803))
* **openbao:** give the unattended execution plane its own identity ([#1724](https://github.com/dryvist/ansible-proxmox-apps/issues/1724)) ([e5c70ba](https://github.com/dryvist/ansible-proxmox-apps/commit/e5c70bae7cb25a538d9b9b0bc6884daf0286a873))
* **openbao:** grant the converge identity its run-environment documents ([#1737](https://github.com/dryvist/ansible-proxmox-apps/issues/1737)) ([a0d0a8d](https://github.com/dryvist/ansible-proxmox-apps/commit/a0d0a8d3a3ecedf500e0061a23c96ea725a14b28))
* **openbao:** let the semaphore identity mint read-tier GitHub tokens ([#1742](https://github.com/dryvist/ansible-proxmox-apps/issues/1742)) ([d26f4fe](https://github.com/dryvist/ansible-proxmox-apps/commit/d26f4fe543d383e41715a7ea0c04e17785dda1d2))
* **openbao:** mint a repository-scoped docs publisher token from GitHub Actions OIDC ([#1729](https://github.com/dryvist/ansible-proxmox-apps/issues/1729)) ([3ddc82a](https://github.com/dryvist/ansible-proxmox-apps/commit/3ddc82a353a1c4aa8b620534f1e4184fa2a03e3f))
* **openbao:** mint the tofu-github token instead of storing it ([#1726](https://github.com/dryvist/ansible-proxmox-apps/issues/1726)) ([6ce7185](https://github.com/dryvist/ansible-proxmox-apps/commit/6ce7185a3efbd1dfe301638d498ca1ea5d3d3510))
* **openbao:** trust ingress X-Forwarded-For and reconcile bound-CIDR drift ([#1735](https://github.com/dryvist/ansible-proxmox-apps/issues/1735)) ([6bd1b13](https://github.com/dryvist/ansible-proxmox-apps/commit/6bd1b1311f135f5527782bb65793921ebade8942))
* **openbao:** verify AppRole token bounds by logging in, not by reading config ([#1731](https://github.com/dryvist/ansible-proxmox-apps/issues/1731)) ([00ed82b](https://github.com/dryvist/ansible-proxmox-apps/commit/00ed82b01a085946bbd477fa98ea38ebc16d8884))


### Bug Fixes

* **docker_engine:** honour the pinned storage driver on the Docker guests ([#1739](https://github.com/dryvist/ansible-proxmox-apps/issues/1739)) ([9bdfdb8](https://github.com/dryvist/ansible-proxmox-apps/commit/9bdfdb89f27ed4f96eea9e791b948a9c60aaee3a))
* **github_runner:** give every runner incarnation a unique name ([#1721](https://github.com/dryvist/ansible-proxmox-apps/issues/1721)) ([9475284](https://github.com/dryvist/ansible-proxmox-apps/commit/9475284a06c395ea354453bb54cc2c87c16d854e))
* **molecule:** give each CI job its own instance names ([#1741](https://github.com/dryvist/ansible-proxmox-apps/issues/1741)) ([ecddc9b](https://github.com/dryvist/ansible-proxmox-apps/commit/ecddc9be22c0e7ed6d59f0c4983bcad0ce5b9507))
* **molecule:** give the instance's inner Docker a volume for its root ([#1740](https://github.com/dryvist/ansible-proxmox-apps/issues/1740)) ([aa82e56](https://github.com/dryvist/ansible-proxmox-apps/commit/aa82e561d91a34578944b0e80428cbb5993a160b))
* **openbao:** bound the admin AppRole token to the human unlock window ([#1734](https://github.com/dryvist/ansible-proxmox-apps/issues/1734)) ([cb47012](https://github.com/dryvist/ansible-proxmox-apps/commit/cb4701224fdef20049e9e6649aa2b04e647f7133))
* **openbao:** fail the converge when no ingress address is trusted for X-Forwarded-For ([#1743](https://github.com/dryvist/ansible-proxmox-apps/issues/1743)) ([4f23471](https://github.com/dryvist/ansible-proxmox-apps/commit/4f234717f8a2074929c64a4893c49331bfc3f548))
* **openbao:** install curl and jq on the nodes, and name a missing one ([#1730](https://github.com/dryvist/ansible-proxmox-apps/issues/1730)) ([fb15990](https://github.com/dryvist/ansible-proxmox-apps/commit/fb159903b512d8b2c458fa92ea61c9e5db56aa0b))
* **openbao:** tolerate only a genuine-absence answer before a conditional write ([#1678](https://github.com/dryvist/ansible-proxmox-apps/issues/1678)) ([51b20f4](https://github.com/dryvist/ansible-proxmox-apps/commit/51b20f4a26ef7a901546283b2906abd51069a329))
* **submodule:** stop one private submodule failing every unattended clone ([#1723](https://github.com/dryvist/ansible-proxmox-apps/issues/1723)) ([58dc657](https://github.com/dryvist/ansible-proxmox-apps/commit/58dc657402d5cf41d94bce4e0244d3da1df3bd56))
* **syslog:** match the published routing key, which is semaphore_docker ([9a75c2e](https://github.com/dryvist/ansible-proxmox-apps/commit/9a75c2eb14e5023246f3c0ca2217de21b9509d42))

## [4.28.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.27.1...v4.28.0) (2026-09-04)


### Features

* **authelia,syslog:** narrow Semaphore API bypass, ship iac-platform logs ([#1680](https://github.com/dryvist/ansible-proxmox-apps/issues/1680)) ([116a5d9](https://github.com/dryvist/ansible-proxmox-apps/commit/116a5d9ad56e3bff0e8207bebcb86f906965be89))
* **cribl_stream:** alias the cache token counts onto the usage convention ([b171efd](https://github.com/dryvist/ansible-proxmox-apps/commit/b171efdf76e06fd3ec498decfd266012e93dd26a))
* **cribl_stream:** alias the cache token counts onto the usage convention ([27c40c1](https://github.com/dryvist/ansible-proxmox-apps/commit/27c40c18550f00a79fc7995e17f03bc9f36061ad))
* **cribl_stream:** fan Prometheus remote_write to VictoriaMetrics ([02db847](https://github.com/dryvist/ansible-proxmox-apps/commit/02db8479b0cc06ae41ae1943659dbecd73abc4f4))
* **cribl_stream:** map OTLP span identity onto the Langfuse attribute contract ([#1687](https://github.com/dryvist/ansible-proxmox-apps/issues/1687)) ([e046ea7](https://github.com/dryvist/ansible-proxmox-apps/commit/e046ea7f96d093e5d563a9dc40f31b2b2c985e29))
* **cribl:** route OTLP log records to the ai_usage index ([3852e5c](https://github.com/dryvist/ansible-proxmox-apps/commit/3852e5c14dd703b0a5c54d3fa71987be09928554))
* **cribl:** route OTLP log records to the ai_usage index ([c2a3e0d](https://github.com/dryvist/ansible-proxmox-apps/commit/c2a3e0d5e67851c672dd402aa183d48c9dc99ee8))
* **openbao:** add the iac-platform-semaphore workspace identity ([#1681](https://github.com/dryvist/ansible-proxmox-apps/issues/1681)) ([b179574](https://github.com/dryvist/ansible-proxmox-apps/commit/b179574eb875a6b7be09df83d001f623a68a2681))
* **openbao:** finite secret_id TTLs, CIDR binding, scoped admin policy, issuer split, human unlock ([#1692](https://github.com/dryvist/ansible-proxmox-apps/issues/1692)) ([da51e0e](https://github.com/dryvist/ansible-proxmox-apps/commit/da51e0e0f81052b076b48f06a5358e6036939a33))
* **openbao:** generate a per-consumer router key for Open WebUI and LangGraph ([#1709](https://github.com/dryvist/ansible-proxmox-apps/issues/1709)) ([ac190d1](https://github.com/dryvist/ansible-proxmox-apps/commit/ac190d12248cdc886e289be5e2197f7a15e3278b))
* **service_deadman:** watch the github-runner pool for silent drift ([#1694](https://github.com/dryvist/ansible-proxmox-apps/issues/1694)) ([511eca4](https://github.com/dryvist/ansible-proxmox-apps/commit/511eca49585b3c8768034d8567e7dd1b4be21663))
* **status:** add Gatus/Uptime Kuma stack and truthful board probes ([5a1da6d](https://github.com/dryvist/ansible-proxmox-apps/commit/5a1da6d1b841b3e37c737b78eb72679e7ae7d44c))
* **status:** Gatus/Uptime Kuma status stack and board health probes ([c7ab66c](https://github.com/dryvist/ansible-proxmox-apps/commit/c7ab66c16542e269b1114d3f62e93cb621f1965f))


### Bug Fixes

* **ci:** retry the galaxy and loop-device flakes instead of rerunning ([#1703](https://github.com/dryvist/ansible-proxmox-apps/issues/1703)) ([7d316fb](https://github.com/dryvist/ansible-proxmox-apps/commit/7d316fb77f73de399f6f6eba641b729f109efd33))
* **cribl_docker_stack:** raise Stream's memory limit to stop OOM kills ([#1695](https://github.com/dryvist/ansible-proxmox-apps/issues/1695)) ([f73dc91](https://github.com/dryvist/ansible-proxmox-apps/commit/f73dc91ce787d3720f81b698919307f5c01c8f49))
* **cribl_stream:** gate the Langfuse output redeploy on the live endpoint ([#1708](https://github.com/dryvist/ansible-proxmox-apps/issues/1708)) ([779a6e9](https://github.com/dryvist/ansible-proxmox-apps/commit/779a6e93afee7d9396f13d9c23c5816afdcc89eb))
* **cribl_stream:** send Langfuse OTLP to the base endpoint, not the signal path ([#1702](https://github.com/dryvist/ansible-proxmox-apps/issues/1702)) ([97afab5](https://github.com/dryvist/ansible-proxmox-apps/commit/97afab56a4c4653d907b94ece2f6d5c99e6a78e9))
* **cribl_stream:** strip valueless attributes before the Langfuse output ([#1712](https://github.com/dryvist/ansible-proxmox-apps/issues/1712)) ([d97ac58](https://github.com/dryvist/ansible-proxmox-apps/commit/d97ac58e52f6daabaecc1d6ba5d37573400e62fd))
* **grafana_stack:** give the Claude Code metrics dashboard a stable uid ([#1710](https://github.com/dryvist/ansible-proxmox-apps/issues/1710)) ([71ce843](https://github.com/dryvist/ansible-proxmox-apps/commit/71ce843c110951fe0b425daff94bd99f420e4f5d))
* **media-stack:** forward a scoped run's --limit/--tags to the child converge ([#1700](https://github.com/dryvist/ansible-proxmox-apps/issues/1700)) ([f756afd](https://github.com/dryvist/ansible-proxmox-apps/commit/f756afd8620cf5a23a1859fed7362ce98981d967))
* **nautobot:** refuse a seed bundle whose core array assembled empty ([#1696](https://github.com/dryvist/ansible-proxmox-apps/issues/1696)) ([b14a94f](https://github.com/dryvist/ansible-proxmox-apps/commit/b14a94f690fe50fb7f74d065a6d19546794467ee))
* **openbao_secrets:** fail loud on missing or unreadable secrets ([#1691](https://github.com/dryvist/ansible-proxmox-apps/issues/1691)) ([c239fc1](https://github.com/dryvist/ansible-proxmox-apps/commit/c239fc1dea33d13ab14e3f5823e57f71128e4f07))
* **openbao:** constrain the one policy path inventory renders verbatim ([52a6436](https://github.com/dryvist/ansible-proxmox-apps/commit/52a6436bdd8586c97a6df6dd6e51134097b9cedf))
* **openbao:** constrain the one policy path inventory renders verbatim ([72f4248](https://github.com/dryvist/ansible-proxmox-apps/commit/72f4248ac11ea6f363b23b8d8c0ab096b9592565))
* **openbao:** curl the snapshot API on an on-box IPv4 ([#1706](https://github.com/dryvist/ansible-proxmox-apps/issues/1706)) ([53cb576](https://github.com/dryvist/ansible-proxmox-apps/commit/53cb5766beacf8685f98573ef25d391bc457c98f))
* **openbao:** deploy the snapshot timer, fix voter-health self-detection, harden audit forwarding ([#1693](https://github.com/dryvist/ansible-proxmox-apps/issues/1693)) ([59f2fe4](https://github.com/dryvist/ansible-proxmox-apps/commit/59f2fe49605b0445708ca4aff437ec624948102d))
* **openbao:** fail the snapshot leader-gate on local API errors ([#1705](https://github.com/dryvist/ansible-proxmox-apps/issues/1705)) ([c4215b6](https://github.com/dryvist/ansible-proxmox-apps/commit/c4215b6eb42cd1181dee4673db27193c39e740ad))
* **openbao:** reconcile AppRole TTL bounds on existing machine roles ([#1704](https://github.com/dryvist/ansible-proxmox-apps/issues/1704)) ([3aaa1a1](https://github.com/dryvist/ansible-proxmox-apps/commit/3aaa1a1f90a05a07e830d79a421f8096edc91bc4))
* **openbao:** stop the audit trail vanishing for hours at a time ([#1690](https://github.com/dryvist/ansible-proxmox-apps/issues/1690)) ([438dc21](https://github.com/dryvist/ansible-proxmox-apps/commit/438dc21ebff0155fdb87198a6b19d070ff3eb0be))
* **status:** clear ansible-lint blockers on estate-health PR ([7fc6f36](https://github.com/dryvist/ansible-proxmox-apps/commit/7fc6f36b906089a8f4a0efff9e5927c549b93cdb))
* **tests:** drop trailing blank line in cribl_stream assertions ([adac188](https://github.com/dryvist/ansible-proxmox-apps/commit/adac188cc4a2cc58a7b7e8d897ea1d6aeb92e647))
* **tests:** split cribl_stream assertions to stay under token limit ([#1716](https://github.com/dryvist/ansible-proxmox-apps/issues/1716)) ([a9b9e04](https://github.com/dryvist/ansible-proxmox-apps/commit/a9b9e04de639d2d56ad9e58e9ed9bf2112804e7e))

## [4.27.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.27.0...v4.27.1) (2026-08-31)


### Bug Fixes

* **ci:** select changed Molecule scenarios ([#1673](https://github.com/dryvist/ansible-proxmox-apps/issues/1673)) ([a7e81cc](https://github.com/dryvist/ansible-proxmox-apps/commit/a7e81cc1db2fcdf2d154af766e630f1d013d4eee))
* **github_runner:** bound runner disk growth and guard where the data lands ([#1679](https://github.com/dryvist/ansible-proxmox-apps/issues/1679)) ([6c0dde9](https://github.com/dryvist/ansible-proxmox-apps/commit/6c0dde9641e5beda705fe4d2b9d15c68b8c5aa3e))
* **homarr:** send appId on integration.update, and run the diff suites in CI ([#1676](https://github.com/dryvist/ansible-proxmox-apps/issues/1676)) ([5fd5e86](https://github.com/dryvist/ansible-proxmox-apps/commit/5fd5e8611a1d21731d6b4baab1c5ada014e16f5d))

## [4.27.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.26.0...v4.27.0) (2026-08-31)


### Features

* **grafana:** add an infra-metrics datasource and pinned community dashboards ([#1662](https://github.com/dryvist/ansible-proxmox-apps/issues/1662)) ([2147de8](https://github.com/dryvist/ansible-proxmox-apps/commit/2147de85e10e47a8fd805d24ede5b2657ff7e5bb))


### Bug Fixes

* **inventory:** build fronted service URLs from the ingress zone ([#1666](https://github.com/dryvist/ansible-proxmox-apps/issues/1666)) ([66e8519](https://github.com/dryvist/ansible-proxmox-apps/commit/66e851929fc6b1a824c84becc527df0ce2930818))
* **inventory:** reject conflicting Cribl roles ([#1296](https://github.com/dryvist/ansible-proxmox-apps/issues/1296)) ([#1645](https://github.com/dryvist/ansible-proxmox-apps/issues/1645)) ([5a906a0](https://github.com/dryvist/ansible-proxmox-apps/commit/5a906a042a872ea838aef30da054dad303fd848b))
* **openbao:** make the RBAC policy write actually idempotent ([#1665](https://github.com/dryvist/ansible-proxmox-apps/issues/1665)) ([86aea67](https://github.com/dryvist/ansible-proxmox-apps/commit/86aea677eb41d685fce020134001515928c2bc42))
* **prometheus:** build node_exporter targets from node_name, not role ([#1670](https://github.com/dryvist/ansible-proxmox-apps/issues/1670)) ([fe0b7c2](https://github.com/dryvist/ansible-proxmox-apps/commit/fe0b7c2eefbde370226549f3a75add9fa2d76d88))

## [4.26.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.25.2...v4.26.0) (2026-08-31)


### Features

* **authelia:** add run-UI and federated OIDC clients, reconcile operator groups ([#1651](https://github.com/dryvist/ansible-proxmox-apps/issues/1651)) ([16f50cb](https://github.com/dryvist/ansible-proxmox-apps/commit/16f50cbf263fd3cebdcd16ca2225282053b5fe17))
* **grafana:** sign in through Authelia SSO ([#1655](https://github.com/dryvist/ansible-proxmox-apps/issues/1655)) ([9cf9e60](https://github.com/dryvist/ansible-proxmox-apps/commit/9cf9e60081821a283fa22c205ab11b6a502a057b))
* **openbao:** declare a read-only AppRole for the IaC platform deploy ([9fae29b](https://github.com/dryvist/ansible-proxmox-apps/commit/9fae29b88b8b343f09c236e40ad2fe7b30b9973c))
* **openbao:** declare a read-only AppRole for the IaC platform deploy ([#1657](https://github.com/dryvist/ansible-proxmox-apps/issues/1657)) ([993972c](https://github.com/dryvist/ansible-proxmox-apps/commit/993972cc7f6a9c4a55b6d59c9ffe170901f5216a))
* **telemetry:** ship per-task converge timing to the observability platform ([#1650](https://github.com/dryvist/ansible-proxmox-apps/issues/1650)) ([5ba5e5e](https://github.com/dryvist/ansible-proxmox-apps/commit/5ba5e5eb9d9755a89acb1a935327ade4c222a959))


### Bug Fixes

* **authelia:** strip the Digest prefix so OIDC client secrets are hashes, not plaintext ([#1660](https://github.com/dryvist/ansible-proxmox-apps/issues/1660)) ([dc363fe](https://github.com/dryvist/ansible-proxmox-apps/commit/dc363fe09009b87b7da851d1654f93dfd36891b6))
* **openbao:** a denied AppRole existence check is not an absent AppRole ([dc5e24d](https://github.com/dryvist/ansible-proxmox-apps/commit/dc5e24d04a0e85ddc304e62fbbb9e44d9561fb0d))
* **openbao:** build the capability probe's paths without a regex backreference ([ab59134](https://github.com/dryvist/ansible-proxmox-apps/commit/ab59134eef0c578e4093cd652e2be1478c4ea0b0))
* **openbao:** fail the capability gate on a short probe answer, not only an empty one ([5caec43](https://github.com/dryvist/ansible-proxmox-apps/commit/5caec43168642fc4f35875d49b730ecb326b3fe4))
* **openbao:** read capabilities from both response locations, and separate an empty probe from a denial ([#1653](https://github.com/dryvist/ansible-proxmox-apps/issues/1653)) ([ad88199](https://github.com/dryvist/ansible-proxmox-apps/commit/ad88199b790f8a17c57bf88bb8810802ebed35ca))
* **telemetry:** report an interrupted converge instead of nothing ([#1652](https://github.com/dryvist/ansible-proxmox-apps/issues/1652)) ([784405d](https://github.com/dryvist/ansible-proxmox-apps/commit/784405dd6ad86f963cff3a2835fbd933fd806a23))


### Performance

* **openbao:** render RBAC policies on the controller, not the target ([#1649](https://github.com/dryvist/ansible-proxmox-apps/issues/1649)) ([638c5ab](https://github.com/dryvist/ansible-proxmox-apps/commit/638c5abc75b05037e81b1ee2a561aed4792e7caa))

## [4.25.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.25.1...v4.25.2) (2026-08-31)


### Bug Fixes

* **ntp:** support check mode virt detection ([#751](https://github.com/dryvist/ansible-proxmox-apps/issues/751)) ([#1643](https://github.com/dryvist/ansible-proxmox-apps/issues/1643)) ([acb761d](https://github.com/dryvist/ansible-proxmox-apps/commit/acb761ddc2b5288569d9a6dcf8b441de177769ac))
* **openbao:** gate RBAC reconciliation on real, server-reported capability ([#1641](https://github.com/dryvist/ansible-proxmox-apps/issues/1641)) ([0b1f112](https://github.com/dryvist/ansible-proxmox-apps/commit/0b1f11203ecbeea5e6dc8d5295e7699d980af305))
* **renovate:** annotate the two git-pinned collections so Renovate tracks them ([#1646](https://github.com/dryvist/ansible-proxmox-apps/issues/1646)) ([c136f2d](https://github.com/dryvist/ansible-proxmox-apps/commit/c136f2dd250bed9b463198cdf293eea06ae5befa))

## [4.25.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.25.0...v4.25.1) (2026-08-31)


### Bug Fixes

* **openbao:** delegate the reconcile login to the controller ([cc6dc15](https://github.com/dryvist/ansible-proxmox-apps/commit/cc6dc159381c370820ab1c9c2cabed3c5cf8118d))
* **openbao:** gate SSH-engine and auth-method bootstrap out of reconcile mode ([#1638](https://github.com/dryvist/ansible-proxmox-apps/issues/1638)) ([b25b6fa](https://github.com/dryvist/ansible-proxmox-apps/commit/b25b6fab173f0cd4968332a04134850df0456bcf))
* **openbao:** reconcile declared RBAC without an operator token ([7870545](https://github.com/dryvist/ansible-proxmox-apps/commit/7870545652050e5a7edd96b4a2038e6afccedec3))
* **openbao:** skip plugin-registering engines in reconcile mode ([#1637](https://github.com/dryvist/ansible-proxmox-apps/issues/1637)) ([acf5ef3](https://github.com/dryvist/ansible-proxmox-apps/commit/acf5ef3f2e7ffbd16393815ba1fde9174cdcdad1))


### Performance

* **ansible:** profile tasks and stop batching the openbao group ([#1636](https://github.com/dryvist/ansible-proxmox-apps/issues/1636)) ([cb2c660](https://github.com/dryvist/ansible-proxmox-apps/commit/cb2c6601457528dfe67932efb6f4bbc43b86f1e4))

## [4.25.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.24.0...v4.25.0) (2026-08-30)


### Features

* **playbooks:** verify Grafana actually loaded the provisioned dashboards ([#1628](https://github.com/dryvist/ansible-proxmox-apps/issues/1628)) ([150c3cc](https://github.com/dryvist/ansible-proxmox-apps/commit/150c3cc1f1f9873c47eafd9954797d347c56bdae))

## [4.24.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.23.0...v4.24.0) (2026-08-30)


### Features

* **grafana_stack:** add four AI-usage dashboards and their collector ([#1626](https://github.com/dryvist/ansible-proxmox-apps/issues/1626)) ([2367f2a](https://github.com/dryvist/ansible-proxmox-apps/commit/2367f2a0801f0790567c7cecc85e007162d4bec4))

## [4.23.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.22.0...v4.23.0) (2026-08-30)


### Features

* **grafana:** add grafana_stack role (Grafana + VictoriaMetrics compose stack) ([#1621](https://github.com/dryvist/ansible-proxmox-apps/issues/1621)) ([0e71012](https://github.com/dryvist/ansible-proxmox-apps/commit/0e710126d4daf1bef685acbee747a04db044a452))
* **homarr:** converge board tiles from the shared dashboard catalog ([a0932fc](https://github.com/dryvist/ansible-proxmox-apps/commit/a0932fc14fd793bcd80df4cb58961019985e2cac))

## [4.22.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.21.0...v4.22.0) (2026-08-28)


### Features

* **dashboards:** split Glance by audience and drop the exclude list ([#1614](https://github.com/dryvist/ansible-proxmox-apps/issues/1614)) ([7628491](https://github.com/dryvist/ansible-proxmox-apps/commit/76284918c31b3547dbbeb724cf0012cecde13f07))


### Bug Fixes

* **homepage:** build and run on a pinned Node 24 with a pinned bun prefix ([#1615](https://github.com/dryvist/ansible-proxmox-apps/issues/1615)) ([f01490d](https://github.com/dryvist/ansible-proxmox-apps/commit/f01490d5d13aefc8190e2f807c1b0ddfd99dd67e))
* **homepage:** build and run on a pinned Node 24, not Debian's Node 20 ([fe154f3](https://github.com/dryvist/ansible-proxmox-apps/commit/fe154f34c7848fc53839526a3a847a323e702a9d))
* **homepage:** build with pnpm installed by bun, not corepack ([#1613](https://github.com/dryvist/ansible-proxmox-apps/issues/1613)) ([b6503de](https://github.com/dryvist/ansible-proxmox-apps/commit/b6503dedcd5eb005d88ba4c3147cccb1f0d983a0))
* **homepage:** pin bun's global prefix so the build finds pnpm ([54917aa](https://github.com/dryvist/ansible-proxmox-apps/commit/54917aa176df65c6769598e23918c91b158c3258))
* **homepage:** run the vendor image instead of building from source ([#1616](https://github.com/dryvist/ansible-proxmox-apps/issues/1616)) ([27c5133](https://github.com/dryvist/ansible-proxmox-apps/commit/27c5133fa1dbd773815e19c9ca5740c58bd6f4a5))

## [4.21.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.20.0...v4.21.0) (2026-08-28)


### Features

* **dashboards:** auto-populated Homepage and Glance boards from the ingress table ([#1604](https://github.com/dryvist/ansible-proxmox-apps/issues/1604)) ([e363d4c](https://github.com/dryvist/ansible-proxmox-apps/commit/e363d4c04055638125a9b7f82062fd4d7d35163b))
* **dashboards:** converge the Homepage and Glance boards from site.yml ([#1606](https://github.com/dryvist/ansible-proxmox-apps/issues/1606)) ([e70dc0b](https://github.com/dryvist/ansible-proxmox-apps/commit/e70dc0b9e07320a457ddbf3a3687e8b3297ad8f3))


### Bug Fixes

* **dashboards:** export every catalog default the boards consume ([#1608](https://github.com/dryvist/ansible-proxmox-apps/issues/1608)) ([79b4084](https://github.com/dryvist/ansible-proxmox-apps/commit/79b4084af87e382f2d81f2dcaeabc0a6d364f54c))
* **dashboards:** export the group order and build homepage with pnpm ([#1607](https://github.com/dryvist/ansible-proxmox-apps/issues/1607)) ([956b82f](https://github.com/dryvist/ansible-proxmox-apps/commit/956b82fb0f583e2267da4b0affe6a29ff0e07d8a))

## [4.20.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.19.0...v4.20.0) (2026-08-28)


### Features

* **github_runner:** host /var/lib/docker on a dedicated data disk ([#1593](https://github.com/dryvist/ansible-proxmox-apps/issues/1593)) ([f82f666](https://github.com/dryvist/ansible-proxmox-apps/commit/f82f66661dada479c5f3687155666b9ea2afcf64))
* **github_runner:** run the runner fleet in ephemeral mode ([#1595](https://github.com/dryvist/ansible-proxmox-apps/issues/1595)) ([18d077c](https://github.com/dryvist/ansible-proxmox-apps/commit/18d077c9cdd3513f2355feee12320d83291ad393))
* **nautobot:** bind each node's management IP ([#1591](https://github.com/dryvist/ansible-proxmox-apps/issues/1591)) ([43b70af](https://github.com/dryvist/ansible-proxmox-apps/commit/43b70afa2530f74a56e68fbb092072d13187e47c))
* **nautobot:** discover drive serials from the live nodes ([#1582](https://github.com/dryvist/ansible-proxmox-apps/issues/1582)) ([9f53b33](https://github.com/dryvist/ansible-proxmox-apps/commit/9f53b334b03e66db260c72114ad86409c9c49836))
* **nautobot:** sync VM vcpus, memory and disk from the published inventory ([#1587](https://github.com/dryvist/ansible-proxmox-apps/issues/1587)) ([8b779e7](https://github.com/dryvist/ansible-proxmox-apps/commit/8b779e7bd9dd67ab82b6876110cafb66ee452fa9))
* **proxmox_backup_server:** host the datastore on its own filesystem ([#1596](https://github.com/dryvist/ansible-proxmox-apps/issues/1596)) ([73f07a8](https://github.com/dryvist/ansible-proxmox-apps/commit/73f07a8abc481c0216fbc1a22fbe60ee30f068e5))
* **proxmox_backup_server:** install PBS from the community repository ([#1594](https://github.com/dryvist/ansible-proxmox-apps/issues/1594)) ([777e292](https://github.com/dryvist/ansible-proxmox-apps/commit/777e292212344f37695db8b872bb8bc6b97688c7))
* **zammad:** add svc-splunk service account and its own API token ([#1579](https://github.com/dryvist/ansible-proxmox-apps/issues/1579)) ([253c7a7](https://github.com/dryvist/ansible-proxmox-apps/commit/253c7a79a6f99190da80870a77b3e19e71242d2e))


### Bug Fixes

* **nautobot:** drive sync lost all 19 records while reporting SUCCESS ([#1584](https://github.com/dryvist/ansible-proxmox-apps/issues/1584)) ([62e54df](https://github.com/dryvist/ansible-proxmox-apps/commit/62e54df57ce5244072c9861e8545b278385e6f72))
* **nautobot:** drop a seed job whose bundle slice is empty ([#1592](https://github.com/dryvist/ansible-proxmox-apps/issues/1592)) ([9fcb57c](https://github.com/dryvist/ansible-proxmox-apps/commit/9fcb57cec7a29ced6eb515fbfd705071021aeb84))
* **nautobot:** treat unprogrammed DMI defaults as absent serials ([d91c3f9](https://github.com/dryvist/ansible-proxmox-apps/commit/d91c3f941a01ce0f71b8e6b4ea86929b48dbd490))
* **nautobot:** treat unprogrammed DMI defaults as absent serials ([93c9209](https://github.com/dryvist/ansible-proxmox-apps/commit/93c9209260446dbead1836df740447b66339922a))
* **nautobot:** write "" not None to NOT NULL columns, and set discovered ([#1585](https://github.com/dryvist/ansible-proxmox-apps/issues/1585)) ([2a40906](https://github.com/dryvist/ansible-proxmox-apps/commit/2a409069bf91516ae5cda63ccfbedc648b7a2b17))
* **postgres:** stop re-authorizing decommissioned puller key on database guests ([97ae528](https://github.com/dryvist/ansible-proxmox-apps/commit/97ae5289126a7f11ad14bdd460c3066dd57ea09b))
* **postgres:** stop re-authorizing decommissioned pve2 puller key ([1936de9](https://github.com/dryvist/ansible-proxmox-apps/commit/1936de9ba1028f40b430f31964f168d94b891cc9))

## [4.19.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.18.0...v4.19.0) (2026-08-23)


### Features

* **openbao:** add llm-router-write single-secret writer identity ([#1577](https://github.com/dryvist/ansible-proxmox-apps/issues/1577)) ([b46cc9c](https://github.com/dryvist/ansible-proxmox-apps/commit/b46cc9cb3cbcc7a4edc366ac2dfa945840d03817))
* **openbao:** say so when provisioning is skipped for want of a token ([#1576](https://github.com/dryvist/ansible-proxmox-apps/issues/1576)) ([3dbcdc2](https://github.com/dryvist/ansible-proxmox-apps/commit/3dbcdc27848c4813801e49f2e366571d33109a8b))

## [4.18.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.17.0...v4.18.0) (2026-08-22)


### Features

* **openbao:** add standing operator master-admin AppRole ([8afd59e](https://github.com/dryvist/ansible-proxmox-apps/commit/8afd59e59666a1355735f3b6b0a2a8292ee9cf1f))
* **openbao:** add standing operator master-admin AppRole ([3d4dcdf](https://github.com/dryvist/ansible-proxmox-apps/commit/3d4dcdf6a4c218d7884ffc1c15777776956a0fa7))
* **openbao:** grant the converge AppRole a read on the NAS account secret ([#1572](https://github.com/dryvist/ansible-proxmox-apps/issues/1572)) ([161153f](https://github.com/dryvist/ansible-proxmox-apps/commit/161153f47e03fd406cb57b63fe8acdce5729b158))
* **postgres:** add the litellm database to the ai-VLAN cluster ([#1570](https://github.com/dryvist/ansible-proxmox-apps/issues/1570)) ([811f83b](https://github.com/dryvist/ansible-proxmox-apps/commit/811f83b4f38cbd26642611a9602065992070c6fc))

## [4.17.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.16.0...v4.17.0) (2026-08-21)


### Features

* **authelia:** register Homarr and Langfuse OIDC clients ([#1554](https://github.com/dryvist/ansible-proxmox-apps/issues/1554)) ([0c1b075](https://github.com/dryvist/ansible-proxmox-apps/commit/0c1b075750da8e26b6292366caf78647c05dbe89))
* **homarr:** configure integrations from OpenBao over the Homarr API ([#1539](https://github.com/dryvist/ansible-proxmox-apps/issues/1539)) ([2a974a1](https://github.com/dryvist/ansible-proxmox-apps/commit/2a974a151d6586997fa5d9032322467404969c39))
* **homarr:** enable Authelia OIDC login ([#1555](https://github.com/dryvist/ansible-proxmox-apps/issues/1555)) ([522c636](https://github.com/dryvist/ansible-proxmox-apps/commit/522c6360539fb0554ad031f782d5bd0f00f696b2))
* **openbao:** grant LiteLLM provider credential leaves ([5d64c48](https://github.com/dryvist/ansible-proxmox-apps/commit/5d64c48cef116430c89b517fedb5c84e5c10967f))
* **openbao:** grant LiteLLM provider credential leaves ([7f45cbf](https://github.com/dryvist/ansible-proxmox-apps/commit/7f45cbff48c8805192bb36aa0322e0560c46201d))
* **postgres:** confine the standby puller's key to a read-only rsync ([2015859](https://github.com/dryvist/ansible-proxmox-apps/commit/2015859f49faa7e2fd3ecfbf2e44b43aab5be2b3))
* **zammad:** declare ticket_number_increment with a 7-digit minimum ([7fbf37f](https://github.com/dryvist/ansible-proxmox-apps/commit/7fbf37f04cda6fc8d2cc1f36baf00490eb31ac4f))
* **zammad:** declare ticket_number_increment with a 7-digit minimum ([fdb30a7](https://github.com/dryvist/ansible-proxmox-apps/commit/fdb30a7e2306a3ee466eb8333e6e54b73e7e6661))


### Bug Fixes

* **cribl_stream:** restore cribl_stream_splunk_hec_tls default ([ced3364](https://github.com/dryvist/ansible-proxmox-apps/commit/ced3364df51f434b2f41522446fb2cf8232c0295))
* **dns:** front splunk web UI through the shared ingress VIP ([e1d665a](https://github.com/dryvist/ansible-proxmox-apps/commit/e1d665ad3368d926b4f3916c1590a75173311262))
* **dns:** front splunk web UI through the shared ingress VIP ([063bb50](https://github.com/dryvist/ansible-proxmox-apps/commit/063bb50248b3dfa228defb97dd8ff0f1f54bbe4e))
* **github_runner:** read injected token at play boundary ([#1562](https://github.com/dryvist/ansible-proxmox-apps/issues/1562)) ([f48c034](https://github.com/dryvist/ansible-proxmox-apps/commit/f48c034017095295aef796ff0fe8a7812839ddd0))
* **inventory:** restore litellm's dedicated syslog route for llm_router_group ([#1544](https://github.com/dryvist/ansible-proxmox-apps/issues/1544)) ([ed248a2](https://github.com/dryvist/ansible-proxmox-apps/commit/ed248a2f3903f545bfd24fba6476525002115100))
* **molecule:** derive expected policy names outside the assert conditional ([#1558](https://github.com/dryvist/ansible-proxmox-apps/issues/1558)) ([8d5e9eb](https://github.com/dryvist/ansible-proxmox-apps/commit/8d5e9ebd2717ee745fd0918a7d30e1cf82871870))
* **scripts,inventory:** port converge guards; add llm_router_group tag mapping ([#1545](https://github.com/dryvist/ansible-proxmox-apps/issues/1545)) ([a130ef8](https://github.com/dryvist/ansible-proxmox-apps/commit/a130ef8fec7cdd4fe2197014797233d3b280b0ec))
* **scripts:** refuse a converge from a dirty working tree ([#1547](https://github.com/dryvist/ansible-proxmox-apps/issues/1547)) ([b4da140](https://github.com/dryvist/ansible-proxmox-apps/commit/b4da1409387fbedd59f6458b9f6efc104c14b367))
* use Langfuse v4 OTLP endpoint ([6023fbd](https://github.com/dryvist/ansible-proxmox-apps/commit/6023fbdd0a87cd0954aa5a6033dc0c0275b0447e))
* use Langfuse v4 OTLP trace endpoint ([2c996c6](https://github.com/dryvist/ansible-proxmox-apps/commit/2c996c68dfc48fd35146ab67a8c04827d8a47358))


### Performance

* **ci:** run the checks a change needs ([#1470](https://github.com/dryvist/ansible-proxmox-apps/issues/1470)) ([ee06451](https://github.com/dryvist/ansible-proxmox-apps/commit/ee06451f8d1c78af16bb731943bda946c315579d))

## [4.16.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.15.2...v4.16.0) (2026-08-15)


### Features

* **pgbackrest:** add a secrets-external mount path to fetch-openbao-secrets.sh ([#1529](https://github.com/dryvist/ansible-proxmox-apps/issues/1529)) ([6e4184f](https://github.com/dryvist/ansible-proxmox-apps/commit/6e4184f1cbb1d60e3f2b48996ce03bcbf31aa624))

## [4.15.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.15.1...v4.15.2) (2026-08-15)


### Bug Fixes

* **nautobot:** refuse to seed a node rename instead of duplicating the device ([#1534](https://github.com/dryvist/ansible-proxmox-apps/issues/1534)) ([fa2ef4d](https://github.com/dryvist/ansible-proxmox-apps/commit/fa2ef4d6f1faa29f624b8400bc68891d1be1e128))

## [4.15.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.15.0...v4.15.1) (2026-08-15)


### Bug Fixes

* **nautobot:** declare the export bucket and refuse to render it empty ([#1530](https://github.com/dryvist/ansible-proxmox-apps/issues/1530)) ([03112ab](https://github.com/dryvist/ansible-proxmox-apps/commit/03112abd52b8023c2c5cf59c8a47e93711610b01))

## [4.15.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.14.3...v4.15.0) (2026-08-15)


### Features

* **homarr:** install Homarr from a pinned community-scripts installer ([#1519](https://github.com/dryvist/ansible-proxmox-apps/issues/1519)) ([1e8b37e](https://github.com/dryvist/ansible-proxmox-apps/commit/1e8b37e5f0c0b8e7078e1059afccdaf1b1296ae0))


### Bug Fixes

* **homarr:** let redis start in an unprivileged LXC, and stamp the install honestly ([#1523](https://github.com/dryvist/ansible-proxmox-apps/issues/1523)) ([52fe25b](https://github.com/dryvist/ansible-proxmox-apps/commit/52fe25b742d1f4e73fdd96ce808f3e02c6adfca9))
* **technitium_dns:** derive the AXFR allow-list from live roles, not the vmid guess ([#1522](https://github.com/dryvist/ansible-proxmox-apps/issues/1522)) ([ed0b7b5](https://github.com/dryvist/ansible-proxmox-apps/commit/ed0b7b521b6d82e742845805986eedea6de7b62f))

## [4.14.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.14.2...v4.14.3) (2026-08-15)


### Bug Fixes

* **technitium_dns:** derive zone authority from the live server and stop silent no-op runs ([#1517](https://github.com/dryvist/ansible-proxmox-apps/issues/1517)) ([0e70354](https://github.com/dryvist/ansible-proxmox-apps/commit/0e7035410cdda098046097a78b8bf87dae9ab30d))

## [4.14.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.14.1...v4.14.2) (2026-08-14)


### Bug Fixes

* **nautobot:** emit the seed node name from the desired state ([#1513](https://github.com/dryvist/ansible-proxmox-apps/issues/1513)) ([7dce547](https://github.com/dryvist/ansible-proxmox-apps/commit/7dce547a33d418ddb853866623690f607de13b53))
* **nautobot:** read node commissioning from the desired-state object ([#1512](https://github.com/dryvist/ansible-proxmox-apps/issues/1512)) ([d6edd27](https://github.com/dryvist/ansible-proxmox-apps/commit/d6edd2747bdee362040b226c0026deb52b904abb))

## [4.14.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.14.0...v4.14.1) (2026-08-14)


### Bug Fixes

* **nautobot:** stop the node seed overwriting curated device facts ([#1508](https://github.com/dryvist/ansible-proxmox-apps/issues/1508)) ([8ed60d4](https://github.com/dryvist/ansible-proxmox-apps/commit/8ed60d4c311ccd7aa7b561b8a77a08a2b9538c49))

## [4.14.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.13.2...v4.14.0) (2026-08-13)


### Features

* **zammad:** declare settings and scheduler state in the role ([f53603f](https://github.com/dryvist/ansible-proxmox-apps/commit/f53603f12c3fb7ee7855f23b7a64876d6f452fe1))
* **zammad:** declare settings and scheduler state in the role ([#1504](https://github.com/dryvist/ansible-proxmox-apps/issues/1504)) ([817e6f1](https://github.com/dryvist/ansible-proxmox-apps/commit/817e6f116ff77686f3ee4abbd1742f2d6fa0111c))

## [4.13.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.13.1...v4.13.2) (2026-08-11)


### Bug Fixes

* **windows:** make the WinRM converge path work end to end ([#1493](https://github.com/dryvist/ansible-proxmox-apps/issues/1493)) ([20a28b8](https://github.com/dryvist/ansible-proxmox-apps/commit/20a28b89c47f1ee65b8c41def3e0258e7632d1e2))

## [4.13.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.13.0...v4.13.1) (2026-08-11)


### Bug Fixes

* **openbao:** grant the network workspace read on the object-storage credential ([#1494](https://github.com/dryvist/ansible-proxmox-apps/issues/1494)) ([fb4a47f](https://github.com/dryvist/ansible-proxmox-apps/commit/fb4a47f9acd4db9ce9288377e3f47b1e1d188b38))

## [4.13.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.12.0...v4.13.0) (2026-08-11)


### Features

* **defaults:** read estate-wide defaults from the secret store ([#1486](https://github.com/dryvist/ansible-proxmox-apps/issues/1486)) ([6d63525](https://github.com/dryvist/ansible-proxmox-apps/commit/6d635251b0a2df4d67e36c2fc3ec47379c6282ee))
* **vdi:** keep internal networks reachable when a VDI guest runs a VPN ([#1482](https://github.com/dryvist/ansible-proxmox-apps/issues/1482)) ([8d5789f](https://github.com/dryvist/ansible-proxmox-apps/commit/8d5789f93a738066519cb1a802f3c81aa0806341))


### Bug Fixes

* **vdi:** gate the Windows plays on reachability, not on desired-state `started` ([#1484](https://github.com/dryvist/ansible-proxmox-apps/issues/1484)) ([353a0fa](https://github.com/dryvist/ansible-proxmox-apps/commit/353a0fad2b586d9711d25ff6ff30665275bc8dfd))
* **windows:** stop the delegated WinRM wait from sudoing on the control node ([#1485](https://github.com/dryvist/ansible-proxmox-apps/issues/1485)) ([7886251](https://github.com/dryvist/ansible-proxmox-apps/commit/7886251571a9aacd76b38d7e7b58438b59388046))

## [4.12.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.11.0...v4.12.0) (2026-08-10)


### Features

* **postgres:** add per-repo pgBackRest encryption support ([#1474](https://github.com/dryvist/ansible-proxmox-apps/issues/1474)) ([b7a833f](https://github.com/dryvist/ansible-proxmox-apps/commit/b7a833fbc84bd38c92887ae205b7a5adf7679685))


### Performance

* **ci:** let Molecule use the runner slots the fleet already has ([#1476](https://github.com/dryvist/ansible-proxmox-apps/issues/1476)) ([5e55e51](https://github.com/dryvist/ansible-proxmox-apps/commit/5e55e510cc82faf569908fd1fab2563bad55b348))

## [4.11.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.10.0...v4.11.0) (2026-08-10)


### Features

* **openbao:** seed and grant the hermes-ui app secrets ([#1415](https://github.com/dryvist/ansible-proxmox-apps/issues/1415)) ([a9e2c31](https://github.com/dryvist/ansible-proxmox-apps/commit/a9e2c31ad59b58c017aaed7b4cf27ec7ecd0b30a))


### Bug Fixes

* **ci:** bound Molecule across the fleet, not just within one run ([#1468](https://github.com/dryvist/ansible-proxmox-apps/issues/1468)) ([611bdd0](https://github.com/dryvist/ansible-proxmox-apps/commit/611bdd0c757a4b095225da3ef464c2b14b65f16c))

## [4.10.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.9.0...v4.10.0) (2026-08-10)


### Features

* **download_vpn:** make the content-boundary controls converge-enforced ([#1443](https://github.com/dryvist/ansible-proxmox-apps/issues/1443)) ([5487aa2](https://github.com/dryvist/ansible-proxmox-apps/commit/5487aa2391d4dd863e9b4d2e83ce56eddcea0563))
* **nautobot:** ingest the hardware inventory as Devices and Modules ([#1449](https://github.com/dryvist/ansible-proxmox-apps/issues/1449)) ([23e89a6](https://github.com/dryvist/ansible-proxmox-apps/commit/23e89a6a7c10f4b167bfc66d53e3c775ce6c8846))
* **nautobot:** make inventory ingest event-based and its absence loud ([#1437](https://github.com/dryvist/ansible-proxmox-apps/issues/1437)) ([d17e715](https://github.com/dryvist/ansible-proxmox-apps/commit/d17e7157fe832a8a216e8ebae4c32cb8093c11c8))
* **servarr:** enable built-in auto-update for the *arr stack ([#1434](https://github.com/dryvist/ansible-proxmox-apps/issues/1434)) ([2ee1262](https://github.com/dryvist/ansible-proxmox-apps/commit/2ee12629f6582c1fbfbcb92fbf09baf637598cec))
* **site:** converge the media stack from its pinned submodule ([#1461](https://github.com/dryvist/ansible-proxmox-apps/issues/1461)) ([eef88a3](https://github.com/dryvist/ansible-proxmox-apps/commit/eef88a3b43d47c97975aee584192c30cf27b9d62))


### Bug Fixes

* **ci:** run only the Molecule scenarios a change can affect ([#1444](https://github.com/dryvist/ansible-proxmox-apps/issues/1444)) ([4ad4f69](https://github.com/dryvist/ansible-proxmox-apps/commit/4ad4f696b1dbdb6da43a16d2d8e00db063ac9542))
* **download_vpn:** assert the input chain, not just the output chain ([#1451](https://github.com/dryvist/ansible-proxmox-apps/issues/1451)) ([e4eb4d6](https://github.com/dryvist/ansible-proxmox-apps/commit/e4eb4d65e9db62249357d088e900583c350d59bf))
* **download_vpn:** stop the leak check from latching the client off ([#1456](https://github.com/dryvist/ansible-proxmox-apps/issues/1456)) ([00588a4](https://github.com/dryvist/ansible-proxmox-apps/commit/00588a43fd7490e5e1da48d6abad13c15ac0d299))
* **download_vpn:** survive the daemon re-binding just after it first answers ([#1454](https://github.com/dryvist/ansible-proxmox-apps/issues/1454)) ([bf30b73](https://github.com/dryvist/ansible-proxmox-apps/commit/bf30b730bb0a52e643f4e27c81ac3322a133d777))
* **download_vpn:** take the credential out of the leak check, and deploy it first ([#1457](https://github.com/dryvist/ansible-proxmox-apps/issues/1457)) ([b1d80c6](https://github.com/dryvist/ansible-proxmox-apps/commit/b1d80c6bcd5612d4ded14aba21bf6cd76b399c86))
* **nautobot:** pass job_kwargs so plain seed jobs actually run ([#1462](https://github.com/dryvist/ansible-proxmox-apps/issues/1462)) ([0736c00](https://github.com/dryvist/ansible-proxmox-apps/commit/0736c00959df97b3cbee7f7d20638cdaecbe80cd))
* **nautobot:** pin the Python packages so the venv tracks upstream ([#1442](https://github.com/dryvist/ansible-proxmox-apps/issues/1442)) ([2d8a26f](https://github.com/dryvist/ansible-proxmox-apps/commit/2d8a26ffcd39dea9535c139c7c1e40ab877c4c8a))
* **openbao_secrets:** stop the delegated publish escalating on the control node ([#1439](https://github.com/dryvist/ansible-proxmox-apps/issues/1439)) ([f4c26a1](https://github.com/dryvist/ansible-proxmox-apps/commit/f4c26a1e9de4772a2fd52090f41a08b5c7f5e346))
* **servarr_wiring:** enforce the indexer floor where the settings actually live ([#1453](https://github.com/dryvist/ansible-proxmox-apps/issues/1453)) ([30f4207](https://github.com/dryvist/ansible-proxmox-apps/commit/30f420717e1228df50c7209a07c7c567cb1c4583))
* **servarr_wiring:** read the enforced settings from the right place, and stop printing credentials ([#1447](https://github.com/dryvist/ansible-proxmox-apps/issues/1447)) ([70c6ef4](https://github.com/dryvist/ansible-proxmox-apps/commit/70c6ef400c413b46b28bc0c33376ab7a94f48925))
* **sortarr:** stop enrolling an app with no database in SQLite backups ([#1450](https://github.com/dryvist/ansible-proxmox-apps/issues/1450)) ([e1b5f85](https://github.com/dryvist/ansible-proxmox-apps/commit/e1b5f85774524767f42cbd9eedd525c8d07d79c2))
* **validate-media:** read indexer settings from the right place, and stop printing credentials ([#1448](https://github.com/dryvist/ansible-proxmox-apps/issues/1448)) ([daa335b](https://github.com/dryvist/ansible-proxmox-apps/commit/daa335b469bd5650a66b6a1d163dd57d9cf9ec77))

## [4.9.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.8.1...v4.9.0) (2026-08-09)


### Features

* **authelia:** register a second OIDC client for Donna's dashboard ([#1421](https://github.com/dryvist/ansible-proxmox-apps/issues/1421)) ([dc75bfe](https://github.com/dryvist/ansible-proxmox-apps/commit/dc75bfecacc719d7b9a558f383409be5bc1fccff))
* **nautobot:** close inventory group gaps and query dns_name ([#1438](https://github.com/dryvist/ansible-proxmox-apps/issues/1438)) ([381d3f7](https://github.com/dryvist/ansible-proxmox-apps/commit/381d3f70ec01c1b34a17abc225f917c25002eb5c))
* **nautobot:** gate the S3 export on an ingest having run since the last one ([#1413](https://github.com/dryvist/ansible-proxmox-apps/issues/1413)) ([c1589be](https://github.com/dryvist/ansible-proxmox-apps/commit/c1589becd62291324a6d1d9630685fb527432b92))
* **openbao:** add scheduled Slack app-config token rotation timer ([#1418](https://github.com/dryvist/ansible-proxmox-apps/issues/1418)) ([ddfa95f](https://github.com/dryvist/ansible-proxmox-apps/commit/ddfa95f0439e1f39f1b5a3a12e4769cd05bf38b2))
* **openbao:** add slack-ops AppRole for the Slack channel bot token ([#1420](https://github.com/dryvist/ansible-proxmox-apps/issues/1420)) ([1ebb647](https://github.com/dryvist/ansible-proxmox-apps/commit/1ebb647143073d55fe686a2a089aab4bd996a867))
* **openbao:** grant slack-admin create+read on platform/slack-app-* ([#1417](https://github.com/dryvist/ansible-proxmox-apps/issues/1417)) ([baea93f](https://github.com/dryvist/ansible-proxmox-apps/commit/baea93f8a338ef6194ce3bdf3329332225b91dfd))
* **servarr_wiring:** enforce freeleech-only + seed criteria on private Prowlarr indexers ([#1429](https://github.com/dryvist/ansible-proxmox-apps/issues/1429)) ([9375e5e](https://github.com/dryvist/ansible-proxmox-apps/commit/9375e5e304ae205c4dbc78fda77a296a226b5093))
* **validate-media:** extend suite to validate the whole *arr stack ([#1431](https://github.com/dryvist/ansible-proxmox-apps/issues/1431)) ([b9426d1](https://github.com/dryvist/ansible-proxmox-apps/commit/b9426d14a3c47d0a988394665f59de5b46573d5d))


### Bug Fixes

* **cribl_stream:** derive source from the raw syslog line ([#1427](https://github.com/dryvist/ansible-proxmox-apps/issues/1427)) ([6576a1c](https://github.com/dryvist/ansible-proxmox-apps/commit/6576a1c2820ed6b19c18b3e143b0808be16f8db0))
* **cribl_stream:** stamp source from the syslog appname in ai_stamp ([#1422](https://github.com/dryvist/ansible-proxmox-apps/issues/1422)) ([433897d](https://github.com/dryvist/ansible-proxmox-apps/commit/433897ddf63c23c74a687317206cc0141565184f))
* **download_vpn:** derive LAN interface/IP from interface facts, never the tunnel ([#1426](https://github.com/dryvist/ansible-proxmox-apps/issues/1426)) ([b556039](https://github.com/dryvist/ansible-proxmox-apps/commit/b556039cba482d3d4a6122b8582ca9acfc0ead1d))
* **download_vpn:** give the challenge solver a writable home ([#1435](https://github.com/dryvist/ansible-proxmox-apps/issues/1435)) ([bc1672f](https://github.com/dryvist/ansible-proxmox-apps/commit/bc1672f5c46c1e3a3a740fcf50630d2aa1862197))
* **download_vpn:** install xvfb so the challenge solver can start ([#1430](https://github.com/dryvist/ansible-proxmox-apps/issues/1430)) ([db15330](https://github.com/dryvist/ansible-proxmox-apps/commit/db153304a8f173e7d60e2351cca07a55499f1d8d))
* **download_vpn:** remove qBittorrent seeding capacity caps ([#1425](https://github.com/dryvist/ansible-proxmox-apps/issues/1425)) ([b809283](https://github.com/dryvist/ansible-proxmox-apps/commit/b80928348c83fb1c4de2c2594290a191e508ea64))
* **download_vpn:** scope WebUI auth bypass to the container subnet ([#1428](https://github.com/dryvist/ansible-proxmox-apps/issues/1428)) ([41388d4](https://github.com/dryvist/ansible-proxmox-apps/commit/41388d4530e0c2b861ee2dded58619143456f54d))
* **download_vpn:** stop-not-delete share limits, input-chain drop, download-client removal settings ([#1423](https://github.com/dryvist/ansible-proxmox-apps/issues/1423)) ([a8f73a2](https://github.com/dryvist/ansible-proxmox-apps/commit/a8f73a2a87248e8b081e6ffb999d72651fa60acf))
* **molecule:** assert the image the sortarr role declares, not a copy ([#1436](https://github.com/dryvist/ansible-proxmox-apps/issues/1436)) ([3624f84](https://github.com/dryvist/ansible-proxmox-apps/commit/3624f84dad9b24f526e0dd56cf302c3f469e39de))
* **openbao:** grant create on slack-admin policy and unexpire its secret_id ([#1416](https://github.com/dryvist/ansible-proxmox-apps/issues/1416)) ([9cd7194](https://github.com/dryvist/ansible-proxmox-apps/commit/9cd7194dcb21bc073825a7c31ee93870dba50db5))
* **openbao:** remove slack-poc OAuthapp definitions ([#1419](https://github.com/dryvist/ansible-proxmox-apps/issues/1419)) ([186cb9f](https://github.com/dryvist/ansible-proxmox-apps/commit/186cb9f81bdac5ad6b391b04fac9e80c345f7f1d))
* pin sortarr and configarr images so Renovate can track them ([#1433](https://github.com/dryvist/ansible-proxmox-apps/issues/1433)) ([a450c1c](https://github.com/dryvist/ansible-proxmox-apps/commit/a450c1ca3bda2e98cc30c7213752c14b97dbcd86))
* **validate-media:** request response content for the qBittorrent version check ([#1432](https://github.com/dryvist/ansible-proxmox-apps/issues/1432)) ([cba2221](https://github.com/dryvist/ansible-proxmox-apps/commit/cba2221b7e6ae1202134a9663e14e95595de4ae8))

## [4.8.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.8.0...v4.8.1) (2026-08-07)


### Bug Fixes

* **cribl_stream:** render the Langfuse destination unconditionally ([#1409](https://github.com/dryvist/ansible-proxmox-apps/issues/1409)) ([ac1db09](https://github.com/dryvist/ansible-proxmox-apps/commit/ac1db09e2d92d670c9775322ec277bd96da35cd8))

## [4.8.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.7.0...v4.8.0) (2026-08-07)


### Features

* **openbao:** add ai-donna AppRole and isolated KV policy ([#1401](https://github.com/dryvist/ansible-proxmox-apps/issues/1401)) ([4e35e18](https://github.com/dryvist/ansible-proxmox-apps/commit/4e35e180928c0f580dd1df18f61acc65704b92dd))
* **openbao:** add slack-admin read+update KV policy and AppRole ([#1398](https://github.com/dryvist/ansible-proxmox-apps/issues/1398)) ([f420eac](https://github.com/dryvist/ansible-proxmox-apps/commit/f420eac610e72acc0f58383f209c612f99f3c90a))
* **openbao:** generate per-bucket keys for AI session backups ([#1404](https://github.com/dryvist/ansible-proxmox-apps/issues/1404)) ([f21b2e9](https://github.com/dryvist/ansible-proxmox-apps/commit/f21b2e9078c0a13eab21483d49884107a9df4786))
* **openbao:** give the AI session backup its own AppRole ([#1406](https://github.com/dryvist/ansible-proxmox-apps/issues/1406)) ([09e3ab4](https://github.com/dryvist/ansible-proxmox-apps/commit/09e3ab4ed322bc9f8ec083375f177c5a3eba8f6c))
* **syslog:** route the seven AI Docker services to a dedicated syslog family ([#1399](https://github.com/dryvist/ansible-proxmox-apps/issues/1399)) ([a6efbbd](https://github.com/dryvist/ansible-proxmox-apps/commit/a6efbbde11bd02fe5c7a73968c4b11f3b261398c))
* **traefik:** add metrics and tracing, SSO the dashboard, publish generated credentials ([#1396](https://github.com/dryvist/ansible-proxmox-apps/issues/1396)) ([d6412f6](https://github.com/dryvist/ansible-proxmox-apps/commit/d6412f687c0764ce05f0627b9d65a3f3c8c4bf77))
* **windows:** baseline role for RDP-enabled Windows VDI guests ([#1397](https://github.com/dryvist/ansible-proxmox-apps/issues/1397)) ([0de868e](https://github.com/dryvist/ansible-proxmox-apps/commit/0de868e7a9e34458200a1c340882ea1121cf49bf))


### Bug Fixes

* **authelia:** scope each API bypass to its own path prefix ([#1395](https://github.com/dryvist/ansible-proxmox-apps/issues/1395)) ([0316a90](https://github.com/dryvist/ansible-proxmox-apps/commit/0316a906798b712ef0699696df2cba527f9e3679))
* **cribl_stream:** classify *_docker AI sources as syslog inputs by suffix ([#1405](https://github.com/dryvist/ansible-proxmox-apps/issues/1405)) ([4ccf4f9](https://github.com/dryvist/ansible-proxmox-apps/commit/4ccf4f9fc5139c8044f9ef10d5fc29b152ec2b6b))
* **cribl_stream:** stop masking IPv4 out of events bound for Splunk ([e672fdf](https://github.com/dryvist/ansible-proxmox-apps/commit/e672fdf487b07da82b29a805eab7fdff28431449))
* **cribl_stream:** stop masking IPv4 out of events bound for Splunk ([47c9496](https://github.com/dryvist/ansible-proxmox-apps/commit/47c9496b3831a27b564617edf5c3385b15ac4ddd))
* **deps:** bump homelab-contracts pin to eb4d69b4 ([#1393](https://github.com/dryvist/ansible-proxmox-apps/issues/1393)) ([5eab1ed](https://github.com/dryvist/ansible-proxmox-apps/commit/5eab1edcb4a608bef1822d51df0a527379e6ea8b))
* **inventory:** iterate tofu_data.vms values, not its keys ([#1400](https://github.com/dryvist/ansible-proxmox-apps/issues/1400)) ([bd259d2](https://github.com/dryvist/ansible-proxmox-apps/commit/bd259d2d42d2301d2826779695e71656228a9db7))
* **technitium_dns:** write apex ingress-alias records from every resolver ([#1392](https://github.com/dryvist/ansible-proxmox-apps/issues/1392)) ([b2839a1](https://github.com/dryvist/ansible-proxmox-apps/commit/b2839a1f1d4ebff8f138f939f1ed1c0c2541df46))
* **windows:** windows_group needs WinRM, and a Private network category ([#1402](https://github.com/dryvist/ansible-proxmox-apps/issues/1402)) ([9167f98](https://github.com/dryvist/ansible-proxmox-apps/commit/9167f98f0affaad32be4b0c624b6c846b7b1f514))

## [4.7.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.6.0...v4.7.0) (2026-08-04)


### Features

* **object-storage:** add scheduled offsite bucket copies ([#1379](https://github.com/dryvist/ansible-proxmox-apps/issues/1379)) ([db60b76](https://github.com/dryvist/ansible-proxmox-apps/commit/db60b76cfceea618a4fa696aa8746697095ca577))
* **opentofu_cli:** install the OpenTofu CLI on the IaC execution host ([#1368](https://github.com/dryvist/ansible-proxmox-apps/issues/1368)) ([a322266](https://github.com/dryvist/ansible-proxmox-apps/commit/a322266d1ad9293076b0522016837ee6a7052f1e))
* **sonarr_language_audit:** add ffprobe fallback and log/notify toggle ([#1376](https://github.com/dryvist/ansible-proxmox-apps/issues/1376)) ([5374f08](https://github.com/dryvist/ansible-proxmox-apps/commit/5374f089b0fcce73b1a413c0e480e4cad6a4c5d5))
* **sonarr_language_audit:** scheduled read-only audio-language audit ([#1375](https://github.com/dryvist/ansible-proxmox-apps/issues/1375)) ([cc9fa5f](https://github.com/dryvist/ansible-proxmox-apps/commit/cc9fa5fa304ccbcd293de5eaf527d4055ebea360))
* **sonarr:** install mkvtoolnix for media maintenance ([#1373](https://github.com/dryvist/ansible-proxmox-apps/issues/1373)) ([21c56e0](https://github.com/dryvist/ansible-proxmox-apps/commit/21c56e0001fe313c64863d1594424ca3bee9f48b))
* **state:** back application state with the shared database and consistent SQLite copies ([#1382](https://github.com/dryvist/ansible-proxmox-apps/issues/1382)) ([611270e](https://github.com/dryvist/ansible-proxmox-apps/commit/611270e516c17ddb45acdf29091628a0cd940585))
* **technitium_dns:** publish idrac-&lt;node&gt; A records from env single source ([#1367](https://github.com/dryvist/ansible-proxmox-apps/issues/1367)) ([1511242](https://github.com/dryvist/ansible-proxmox-apps/commit/1511242d1c0f6585a43f1c97396385c5f5f4476d))
* **technitium_dns:** reconcile the zone apex to healthy API nodes ([#1366](https://github.com/dryvist/ansible-proxmox-apps/issues/1366)) ([4ab0340](https://github.com/dryvist/ansible-proxmox-apps/commit/4ab0340a193afe73f4d6dfe019460ae781e9c5d7))
* **telemetry:** report whether a converge consumed a current inventory ([#1383](https://github.com/dryvist/ansible-proxmox-apps/issues/1383)) ([eb4a873](https://github.com/dryvist/ansible-proxmox-apps/commit/eb4a87312d6d3eb1d5678811a57f3b0050ea858e))


### Bug Fixes

* **deps:** pin community.proxmox to the proxmox_pct_remote fix commit ([#1369](https://github.com/dryvist/ansible-proxmox-apps/issues/1369)) ([5011f2b](https://github.com/dryvist/ansible-proxmox-apps/commit/5011f2b875d81beba8ea65bbff154060333c713a))
* **download_vpn:** gate FlareSolverr Chromium libs on manage_services ([#1386](https://github.com/dryvist/ansible-proxmox-apps/issues/1386)) ([df8d15c](https://github.com/dryvist/ansible-proxmox-apps/commit/df8d15ce73d0c0f75cbf039a297590cadc24b1bd))
* **download_vpn:** self-heal killswitch, indexer/CF-solver restarts, FlareSolverr deps ([#1374](https://github.com/dryvist/ansible-proxmox-apps/issues/1374)) ([42255d0](https://github.com/dryvist/ansible-proxmox-apps/commit/42255d03f05c7d59e468763bbea149a61bf3d482))
* **haproxy:** stop the health-check timeout cutting idle TCP sessions ([#1384](https://github.com/dryvist/ansible-proxmox-apps/issues/1384)) ([d2b2885](https://github.com/dryvist/ansible-proxmox-apps/commit/d2b28856e1a9da2a680a0b087d0606808ac00b2d))
* **media:** enforce absence of retired remux tooling on every converge ([#1371](https://github.com/dryvist/ansible-proxmox-apps/issues/1371)) ([f119b03](https://github.com/dryvist/ansible-proxmox-apps/commit/f119b03dfdb4fd15ee71665ff4ce2346387aac9a))
* **ntfy:** serve base-url as the proxied service FQDN over HTTPS ([#1377](https://github.com/dryvist/ansible-proxmox-apps/issues/1377)) ([0c32ae3](https://github.com/dryvist/ansible-proxmox-apps/commit/0c32ae3ddfb85d1dd816f946aca1b009af071253))
* **postgres_ai:** declare pgBackRest PITR explicitly for the AI cluster ([#1388](https://github.com/dryvist/ansible-proxmox-apps/issues/1388)) ([d5daed8](https://github.com/dryvist/ansible-proxmox-apps/commit/d5daed8c4466591de9a81037f89d10421a52c2b3))
* **postgres:** scope the pgBackRest stanza to the cluster, not the host ([#1380](https://github.com/dryvist/ansible-proxmox-apps/issues/1380)) ([5bcf25a](https://github.com/dryvist/ansible-proxmox-apps/commit/5bcf25a674a609b65759624b97207effbc617d78))
* **sqlite_backup:** stop the verification probe reporting a change ([#1387](https://github.com/dryvist/ansible-proxmox-apps/issues/1387)) ([9861927](https://github.com/dryvist/ansible-proxmox-apps/commit/986192734659f3fc4e1beb5de7ccec65e08017a8))
* **technitium_dns:** point Traefik-fronted apex records at the ingress VIP ([#1389](https://github.com/dryvist/ansible-proxmox-apps/issues/1389)) ([d4b9a72](https://github.com/dryvist/ansible-proxmox-apps/commit/d4b9a7243285301ebfcfbc04bd6be26ce2b76980))

## [4.6.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.5.0...v4.6.0) (2026-08-03)


### Features

* **openbao:** support independently-scoped github write realms ([#1362](https://github.com/dryvist/ansible-proxmox-apps/issues/1362)) ([e12249b](https://github.com/dryvist/ansible-proxmox-apps/commit/e12249b8060973cb3ae3ae5d981ec90dd5cb1dd7))

## [4.5.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.4.0...v4.5.0) (2026-08-03)


### Features

* **openbao:** grant ai-orchestrator read on the task-board credential ([#1356](https://github.com/dryvist/ansible-proxmox-apps/issues/1356)) ([6751331](https://github.com/dryvist/ansible-proxmox-apps/commit/6751331595b7a75d707ffe8140d12a890b79a6e0))
* **static_site:** bind the role to a host group ([#1359](https://github.com/dryvist/ansible-proxmox-apps/issues/1359)) ([65abab1](https://github.com/dryvist/ansible-proxmox-apps/commit/65abab179f20a51586c7273abe87cbe8a8d528d0))
* **static_site:** serve a static document root over HTTP behind the proxy ([#1358](https://github.com/dryvist/ansible-proxmox-apps/issues/1358)) ([4cbf997](https://github.com/dryvist/ansible-proxmox-apps/commit/4cbf9975ad85323a384319a31c8e4c2283f2b86e))


### Bug Fixes

* **postgres:** align apps with shared primary ([#1352](https://github.com/dryvist/ansible-proxmox-apps/issues/1352)) ([d4e9444](https://github.com/dryvist/ansible-proxmox-apps/commit/d4e9444a303b427f40cab1ab2cf7fd3179f73982))

## [4.4.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.3.1...v4.4.0) (2026-08-03)


### Features

* **openbao:** add non-secret config KV mount with one read-all role ([#1344](https://github.com/dryvist/ansible-proxmox-apps/issues/1344)) ([7e5cf1b](https://github.com/dryvist/ansible-proxmox-apps/commit/7e5cf1b1ccd1cfbb4cff2a724939a2d162d301e9))
* **postgres:** add PITR via pgBackRest with async WAL archiving and an initial full backup ([#1302](https://github.com/dryvist/ansible-proxmox-apps/issues/1302)) ([737e90c](https://github.com/dryvist/ansible-proxmox-apps/commit/737e90c1c4366e25a1ad59a5f7b6c4b2f2fdb87a))


### Bug Fixes

* **download_vpn:** make qbittorrent home vzdump-readable ([#1275](https://github.com/dryvist/ansible-proxmox-apps/issues/1275)) ([94e80f5](https://github.com/dryvist/ansible-proxmox-apps/commit/94e80f5232e5f6a54affb57d593333fc565b9015))
* **openbao:** fail the converge on stale break-glass credential files ([#1304](https://github.com/dryvist/ansible-proxmox-apps/issues/1304)) ([fbaed15](https://github.com/dryvist/ansible-proxmox-apps/commit/fbaed15dcc0d09de70173f51c269d7cfdbffed56))
* **postgres:** wire pg-backup deadman-ping, mirroring syncoid's pattern ([#1326](https://github.com/dryvist/ansible-proxmox-apps/issues/1326)) ([83046e5](https://github.com/dryvist/ansible-proxmox-apps/commit/83046e5ba3447fac7599f59ed7dfe8bcf65bf50a))
* remove host, address and topology literals from a public repo ([#1347](https://github.com/dryvist/ansible-proxmox-apps/issues/1347)) ([81a5886](https://github.com/dryvist/ansible-proxmox-apps/commit/81a5886ba8a9d127282fb09654dfe87781aac9e6))
* **runners:** bound concurrent Molecule scenarios to the host's capacity ([#1345](https://github.com/dryvist/ansible-proxmox-apps/issues/1345)) ([b28ead7](https://github.com/dryvist/ansible-proxmox-apps/commit/b28ead7361a7be8b254579054633ddde87cda734))

## [4.3.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.3.0...v4.3.1) (2026-08-02)


### Bug Fixes

* **ci:** bound Molecule container resource usage and matrix concurrency ([#1336](https://github.com/dryvist/ansible-proxmox-apps/issues/1336)) ([dcd78cb](https://github.com/dryvist/ansible-proxmox-apps/commit/dcd78cb4872c799e76ceec3c7167ba1f41461a22))

## [4.3.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.2.0...v4.3.0) (2026-08-02)


### Features

* **cribl:** route workstation datatype prefix to workstation index ([#1328](https://github.com/dryvist/ansible-proxmox-apps/issues/1328)) ([b7964c6](https://github.com/dryvist/ansible-proxmox-apps/commit/b7964c6e39cdc324e480b42d2c38f5088eeee56b))
* **openbao:** add read-only Raft-voter health telemetry ([#1285](https://github.com/dryvist/ansible-proxmox-apps/issues/1285)) ([250e080](https://github.com/dryvist/ansible-proxmox-apps/commit/250e080b52063a57201d8f25a4618fb1279cc09b))


### Bug Fixes

* **ci:** drop unused id-token: write from ci-fix.yml ([#1337](https://github.com/dryvist/ansible-proxmox-apps/issues/1337)) ([edd8852](https://github.com/dryvist/ansible-proxmox-apps/commit/edd885201e7d83c787d15f9c114a5fae47c98219))
* **ci:** give molecule docker teardown a realistic API timeout ([#1334](https://github.com/dryvist/ansible-proxmox-apps/issues/1334)) ([a8546d1](https://github.com/dryvist/ansible-proxmox-apps/commit/a8546d10b00c8a53e7badd690aa34423e894894e))
* **dns:** never publish an ingress VIP that nothing answers on ([#1298](https://github.com/dryvist/ansible-proxmox-apps/issues/1298)) ([fa84b5d](https://github.com/dryvist/ansible-proxmox-apps/commit/fa84b5d67c014c2eca17c474966f578b13572dfa))
* **postgres:** declare the primary and assert the live topology ([#1299](https://github.com/dryvist/ansible-proxmox-apps/issues/1299)) ([39ebba4](https://github.com/dryvist/ansible-proxmox-apps/commit/39ebba475da7657dc69297808c7248137f645b1c))

## [4.2.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.1.1...v4.2.0) (2026-08-02)


### Features

* **nautobot:** mint a read-only MCP token and publish it to OpenBao ([#1330](https://github.com/dryvist/ansible-proxmox-apps/issues/1330)) ([d1999e3](https://github.com/dryvist/ansible-proxmox-apps/commit/d1999e3c9a8c13bcdf0621217ed5bc69e7a17f94))

## [4.1.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.1.0...v4.1.1) (2026-07-31)


### Bug Fixes

* **apt-proxy:** follow the apt-cacher-ng HA pair via the group, by FQDN ([#1317](https://github.com/dryvist/ansible-proxmox-apps/issues/1317)) ([0499f74](https://github.com/dryvist/ansible-proxmox-apps/commit/0499f74ea0587b6f4f30ca4b48ccf1d5a0b961ee))
* **inventory:** one address fact per guest — delete reserved_ip and its eight copies ([#1316](https://github.com/dryvist/ansible-proxmox-apps/issues/1316)) ([cdb55cd](https://github.com/dryvist/ansible-proxmox-apps/commit/cdb55cdd1c39142b1f5e26eadd706fcfe782a234))
* **renovate:** track the object-storage engine's pre-1.0 releases ([#1323](https://github.com/dryvist/ansible-proxmox-apps/issues/1323)) ([a938d5f](https://github.com/dryvist/ansible-proxmox-apps/commit/a938d5feff890432fad6468664c4ccbe2abbda37))

## [4.1.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v4.0.0...v4.1.0) (2026-07-30)


### Features

* **cribl_stream:** Langfuse OTLP trace leg ([#1295](https://github.com/dryvist/ansible-proxmox-apps/issues/1295)) ([8bbccbd](https://github.com/dryvist/ansible-proxmox-apps/commit/8bbccbd7d93a4f0cd33d72a1919da5972b6e9989))
* **systemd_restart_policy:** back off exponentially instead of retrying flat ([#1306](https://github.com/dryvist/ansible-proxmox-apps/issues/1306)) ([38799a6](https://github.com/dryvist/ansible-proxmox-apps/commit/38799a62d8d69178046839aba52833e591c7bb57))


### Bug Fixes

* **ci:** isolate per-job ANSIBLE_HOME on the shared fleet runners ([#1305](https://github.com/dryvist/ansible-proxmox-apps/issues/1305)) ([fffd821](https://github.com/dryvist/ansible-proxmox-apps/commit/fffd821ba9ee5314748a6039256f66f450d58ce3))
* **cribl:** derive syslog receiver ports from the inventory, not a hand-list ([#1308](https://github.com/dryvist/ansible-proxmox-apps/issues/1308)) ([233b9e9](https://github.com/dryvist/ansible-proxmox-apps/commit/233b9e92d7e06c3a7917e48f0164c2ba3548c318))
* **haproxy:** stop killing idle AI-ingest pipes at the health-check timeout ([#1301](https://github.com/dryvist/ansible-proxmox-apps/issues/1301)) ([109ea8c](https://github.com/dryvist/ansible-proxmox-apps/commit/109ea8c015b80fc1eb294dfc037f32372b70070d))
* **ntp:** mask chrony inside containers instead of only skipping it ([#1307](https://github.com/dryvist/ansible-proxmox-apps/issues/1307)) ([b3c3139](https://github.com/dryvist/ansible-proxmox-apps/commit/b3c3139f34c029384fd36562509859058bb79a81))
* **object_storage:** per-bucket noncurrent expiry, reconciled not add-only ([#1300](https://github.com/dryvist/ansible-proxmox-apps/issues/1300)) ([f7ff6f5](https://github.com/dryvist/ansible-proxmox-apps/commit/f7ff6f55fca5a13309d5ed01e5c1b4a641b8d002))

## [4.0.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v3.5.1...v4.0.0) (2026-07-28)


### ⚠ BREAKING CHANGES

* **openbao:** enumerate converge KV grants instead of platform/apps wildcards ([#1280](https://github.com/dryvist/ansible-proxmox-apps/issues/1280))

### Features

* **vikunja:** declare the operator account and its project access ([#1289](https://github.com/dryvist/ansible-proxmox-apps/issues/1289)) ([9d1b02f](https://github.com/dryvist/ansible-proxmox-apps/commit/9d1b02f77637df9cf34e5fcb2b03de75d1754382))


### Bug Fixes

* **openbao:** dual-mount github/openrouter/acme reads to secrets-external ([#1281](https://github.com/dryvist/ansible-proxmox-apps/issues/1281)) ([7daaab6](https://github.com/dryvist/ansible-proxmox-apps/commit/7daaab606e3d41e3b08ecd049cc7de3b713667c1))
* **openbao:** enumerate converge KV grants instead of platform/apps wildcards ([#1280](https://github.com/dryvist/ansible-proxmox-apps/issues/1280)) ([fcb3fad](https://github.com/dryvist/ansible-proxmox-apps/commit/fcb3fad1765048c040b1f605464d913fef3f65ed))
* **telemetry:** make converge-freshness inert under --check ([#1290](https://github.com/dryvist/ansible-proxmox-apps/issues/1290)) ([4db41ec](https://github.com/dryvist/ansible-proxmox-apps/commit/4db41ec7fee270995ab112349ca522523d81d773))

## [3.5.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v3.5.0...v3.5.1) (2026-07-27)


### Bug Fixes

* **cribl:** consume the shared roles as the dryvist.homelab collection ([f2e5d59](https://github.com/dryvist/ansible-proxmox-apps/commit/f2e5d59604f733ae86034785ce390156d9b54667))

## [3.5.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v3.4.1...v3.5.0) (2026-07-25)


### Features

* **ci:** run gate jobs on the self-hosted runner fleet ([#1237](https://github.com/dryvist/ansible-proxmox-apps/issues/1237)) ([ca71fd5](https://github.com/dryvist/ansible-proxmox-apps/commit/ca71fd5d8737c790e64ea8697ec6ab38d015b059))
* **cribl_stream:** OTLP trace-span ingest to otel_traces index ([#1271](https://github.com/dryvist/ansible-proxmox-apps/issues/1271)) ([3dfdce2](https://github.com/dryvist/ansible-proxmox-apps/commit/3dfdce2f676a44b281314d8ec3f2f91c4f118a47))
* **github_runner:** pre-bake CI toolchain into runner image ([#1244](https://github.com/dryvist/ansible-proxmox-apps/issues/1244)) ([1396cb6](https://github.com/dryvist/ansible-proxmox-apps/commit/1396cb6a1808f171fa84abf1499912b92fbb667c))
* **nautobot:** export the guests, vmid and static-vs-reserved (contract 1.1.0) ([#1269](https://github.com/dryvist/ansible-proxmox-apps/issues/1269)) ([52bfe54](https://github.com/dryvist/ansible-proxmox-apps/commit/52bfe54425373d4b74d2e31f7096f3f4bd211aa9))
* **nautobot:** let each seed source stand alone ([#1257](https://github.com/dryvist/ansible-proxmox-apps/issues/1257)) ([aca05ac](https://github.com/dryvist/ansible-proxmox-apps/commit/aca05ac3387dccbb7da4063c27a92589ef560d29))
* **traefik:** render healthCheck.port for routes probing a non-traffic port ([#1252](https://github.com/dryvist/ansible-proxmox-apps/issues/1252)) ([6499c8c](https://github.com/dryvist/ansible-proxmox-apps/commit/6499c8cc6770d79cb152aa76eadcd286e60a41e3))


### Bug Fixes

* **github_runner:** bump runner to 2.336.0 for node24 actions ([#1247](https://github.com/dryvist/ansible-proxmox-apps/issues/1247)) ([a6431a0](https://github.com/dryvist/ansible-proxmox-apps/commit/a6431a07bbeaa50b4777097b9573f6b0dcec7ace))
* **github_runner:** group_add host docker GID for socket access (runner 2.336.0) ([#1253](https://github.com/dryvist/ansible-proxmox-apps/issues/1253)) ([8b6d31d](https://github.com/dryvist/ansible-proxmox-apps/commit/8b6d31daef557727080a967ac990e5464e7d588b))
* **github_runner:** point terraform runner at renamed tofu-proxmox repo ([#1256](https://github.com/dryvist/ansible-proxmox-apps/issues/1256)) ([2099048](https://github.com/dryvist/ansible-proxmox-apps/commit/2099048dd006fdfcfcca6066329570f6a33c2c76))
* **github_runner:** resolve repo-root requirements.yml in build-files copy ([#1245](https://github.com/dryvist/ansible-proxmox-apps/issues/1245)) ([f376662](https://github.com/dryvist/ansible-proxmox-apps/commit/f37666256624c132a1f25606e82be3a36cbdb5cb))
* **github_runner:** tag the image by build-context hash so drift self-heals ([#1264](https://github.com/dryvist/ansible-proxmox-apps/issues/1264)) ([d2a745a](https://github.com/dryvist/ansible-proxmox-apps/commit/d2a745aaf98bcd6f21fce897b3916d7a185a8e27))
* **keepalived:** HTTPS health probe + preempt_delay for ingress HA ([#1246](https://github.com/dryvist/ansible-proxmox-apps/issues/1246)) ([144751a](https://github.com/dryvist/ansible-proxmox-apps/commit/144751ac1ebad90bd619b76fc5f1c2f44dee7865))
* **netflow:** make netflow the canonical IPFIX index name ([#1270](https://github.com/dryvist/ansible-proxmox-apps/issues/1270)) ([10d1189](https://github.com/dryvist/ansible-proxmox-apps/commit/10d118933b5cd25fdf51261b202a33420f1299e2))
* **technitium_dns:** key ingress aliases by name + keep splunk direct ([#1251](https://github.com/dryvist/ansible-proxmox-apps/issues/1251)) ([b710e00](https://github.com/dryvist/ansible-proxmox-apps/commit/b710e0080a78d2eb3d68c15e43d5be6c51e8515a))
* **tests:** render template fixtures to a per-run directory ([#1268](https://github.com/dryvist/ansible-proxmox-apps/issues/1268)) ([31c59d3](https://github.com/dryvist/ansible-proxmox-apps/commit/31c59d3414c1b57e512503b9e31aed8999401af1))
* **tests:** render template fixtures under RUNNER_TEMP, not fixed /tmp ([#1265](https://github.com/dryvist/ansible-proxmox-apps/issues/1265)) ([f3d9461](https://github.com/dryvist/ansible-proxmox-apps/commit/f3d9461c5db7bed782de987cdaa1cc5df8489c91))
* **tests:** stop template-render plays escalating to root on localhost ([#1258](https://github.com/dryvist/ansible-proxmox-apps/issues/1258)) ([4757361](https://github.com/dryvist/ansible-proxmox-apps/commit/47573619a0ddf4f190209135cfafa88f1b62c902))

## [3.4.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v3.4.0...v3.4.1) (2026-07-23)


### Bug Fixes

* **github_runner:** libicu78 for ubuntu 26.04 base image ([6b7cfc8](https://github.com/dryvist/ansible-proxmox-apps/commit/6b7cfc81263ecddf3b5228f0f0b47a73732e9d07))
* **github_runner:** libicu78 for ubuntu 26.04 base image ([571e77b](https://github.com/dryvist/ansible-proxmox-apps/commit/571e77bd956dcd51bb328a66046437cc3e11237b))

## [3.4.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v3.3.2...v3.4.0) (2026-07-23)


### Features

* **openbao:** broker public Slack channel access ([#1227](https://github.com/dryvist/ansible-proxmox-apps/issues/1227)) ([2d57217](https://github.com/dryvist/ansible-proxmox-apps/commit/2d57217270bc33559e0e95f7d3df2f3cd5e69388))

## [3.3.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v3.3.1...v3.3.2) (2026-07-23)


### Bug Fixes

* **openbao:** create Slack server before selecting it ([4c529ff](https://github.com/dryvist/ansible-proxmox-apps/commit/4c529ffdccba20f81653405aaded872390f9eedb))

## [3.3.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v3.3.0...v3.3.1) (2026-07-22)


### Bug Fixes

* **openbao:** use canonical Slack bootstrap inputs ([#1215](https://github.com/dryvist/ansible-proxmox-apps/issues/1215)) ([8139300](https://github.com/dryvist/ansible-proxmox-apps/commit/81393005d2ee0760f82b314c0a2a87e12086f12b))

## [3.3.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v3.2.6...v3.3.0) (2026-07-22)


### Features

* **openbao:** add isolated Slack OAuth application proof of concept ([#1210](https://github.com/dryvist/ansible-proxmox-apps/issues/1210)) ([f6028eb](https://github.com/dryvist/ansible-proxmox-apps/commit/f6028ebe3142f5274b6659df675cfda8a0f70f14))

## [3.2.6](https://github.com/dryvist/ansible-proxmox-apps/compare/v3.2.5...v3.2.6) (2026-07-22)


### Bug Fixes

* **openbao:** narrow hermes writer policy ([7871532](https://github.com/dryvist/ansible-proxmox-apps/commit/7871532f2ec7885aa844c837a1ae30d93886db60))

## [3.2.5](https://github.com/dryvist/ansible-proxmox-apps/compare/v3.2.4...v3.2.5) (2026-07-22)


### Bug Fixes

* **authelia:** avoid guest sudo for OIDC key ([66f0ba7](https://github.com/dryvist/ansible-proxmox-apps/commit/66f0ba74730a56f024ee14fd634f882af2eeea16))
* **authelia:** avoid guest sudo for OIDC key ([adfd475](https://github.com/dryvist/ansible-proxmox-apps/commit/adfd475cd5e2efc5a10ae4f958cb94129c6beac0))

## [3.2.4](https://github.com/dryvist/ansible-proxmox-apps/compare/v3.2.3...v3.2.4) (2026-07-22)


### Bug Fixes

* **ansible:** disable PTY for PCT transport ([7cc81dd](https://github.com/dryvist/ansible-proxmox-apps/commit/7cc81dd51e8ab7874a54571e62997288c4723331))

## [3.2.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v3.2.2...v3.2.3) (2026-07-22)


### Bug Fixes

* **media:** remove client-specific quality policy ([0e4b89d](https://github.com/dryvist/ansible-proxmox-apps/commit/0e4b89df86502349d4957815ea91eb75a4e5a3c5))
* **media:** remove client-specific quality policy ([58101bf](https://github.com/dryvist/ansible-proxmox-apps/commit/58101bf8edc14f17e4dd9d7f90b866957bb5a78c))
* **media:** retire Apple TV quality policy ([6d20bea](https://github.com/dryvist/ansible-proxmox-apps/commit/6d20beac4c3f1cbffb50b1e54dab2c06f685853e))

## [3.2.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v3.2.1...v3.2.2) (2026-07-22)


### Bug Fixes

* **ansible:** pass owned OpenBao token to child ([bdf1fe0](https://github.com/dryvist/ansible-proxmox-apps/commit/bdf1fe02c6f8472547379f894465e4fc3bdfd976))
* **ansible:** pass owned OpenBao token to child ([b518d20](https://github.com/dryvist/ansible-proxmox-apps/commit/b518d20e088558a2b1ca82f1ff82ea9e6c20c27a))

## [3.2.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v3.2.0...v3.2.1) (2026-07-21)


### Bug Fixes

* **openbao:** allow exact Splunk KV undelete ([03b62cd](https://github.com/dryvist/ansible-proxmox-apps/commit/03b62cd24af878f2e7a80061fe3876199e8f57af))
* **openbao:** allow exact Splunk KV undelete ([9c4dc68](https://github.com/dryvist/ansible-proxmox-apps/commit/9c4dc68324c7164fd5a8490924a68d19bca68437))

## [3.2.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v3.1.2...v3.2.0) (2026-07-21)


### Features

* **ingress:** support path-routed SSO UIs ([#1182](https://github.com/dryvist/ansible-proxmox-apps/issues/1182)) ([35fb449](https://github.com/dryvist/ansible-proxmox-apps/commit/35fb4492114ae80e73b0898d95850beae3e53c1b))

## [3.1.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v3.1.1...v3.1.2) (2026-07-21)


### Bug Fixes

* **dns:** publish cribl-stream-01 apex A record for INC-17123 ([#1178](https://github.com/dryvist/ansible-proxmox-apps/issues/1178)) ([6aa3633](https://github.com/dryvist/ansible-proxmox-apps/commit/6aa3633d1c303b131bb026254e078accea5cf96b))

## [3.1.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v3.1.0...v3.1.1) (2026-07-21)


### Bug Fixes

* **agent_sandbox:** egress probe asserts dual-homing, not bare membership ([#1173](https://github.com/dryvist/ansible-proxmox-apps/issues/1173)) ([ddb2a8c](https://github.com/dryvist/ansible-proxmox-apps/commit/ddb2a8cc287f3c47e50548bac87cb4d7e04d4683))

## [3.1.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v3.0.4...v3.1.0) (2026-07-21)


### Features

* **agent_sandbox:** adversarial egress probe suite ([#1169](https://github.com/dryvist/ansible-proxmox-apps/issues/1169)) ([424a822](https://github.com/dryvist/ansible-proxmox-apps/commit/424a82298e20173aa06cfc5ef3557a8dae11d33d))
* **agent_sandbox:** ship container agent activity logs to Splunk ([#1168](https://github.com/dryvist/ansible-proxmox-apps/issues/1168)) ([21c0d2b](https://github.com/dryvist/ansible-proxmox-apps/commit/21c0d2b7f25d735ff8e38db09f17ef4c79981daa))


### Bug Fixes

* **cribl_stream:** map antigravity-cli-* datatypes to colon sourcetype ([#1167](https://github.com/dryvist/ansible-proxmox-apps/issues/1167)) ([12d2061](https://github.com/dryvist/ansible-proxmox-apps/commit/12d206133283838e73087953d5fcc11396b2a501))
* **cribl_stream:** use _value not value in prometheus_to_netmon eval ([#1166](https://github.com/dryvist/ansible-proxmox-apps/issues/1166)) ([db87ca7](https://github.com/dryvist/ansible-proxmox-apps/commit/db87ca7f3c1964f601ca78025d80ede27740f0e7))

## [3.0.4](https://github.com/dryvist/ansible-proxmox-apps/compare/v3.0.3...v3.0.4) (2026-07-20)


### Bug Fixes

* **postgres:** bind listen_addresses to wildcard, drop network-online race fix ([#1160](https://github.com/dryvist/ansible-proxmox-apps/issues/1160)) ([170001c](https://github.com/dryvist/ansible-proxmox-apps/commit/170001cc97a421816a53c4a081aaa951b817b846))
* **systemd_restart_policy:** default restart to always, not on-failure ([#1162](https://github.com/dryvist/ansible-proxmox-apps/issues/1162)) ([04eb3ca](https://github.com/dryvist/ansible-proxmox-apps/commit/04eb3ca118b9d61f2f0a18c0c03906ba7b4fd28e)), closes [#1161](https://github.com/dryvist/ansible-proxmox-apps/issues/1161)

## [3.0.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v3.0.2...v3.0.3) (2026-07-20)


### Bug Fixes

* **postgres:** wait for network-online before binding ([#1155](https://github.com/dryvist/ansible-proxmox-apps/issues/1155)) ([1bb9e22](https://github.com/dryvist/ansible-proxmox-apps/commit/1bb9e224a695faa969d42b08401959a9a983b884))

## [3.0.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v3.0.1...v3.0.2) (2026-07-20)


### Bug Fixes

* **ci:** pass OPENAI_API_KEY through to the shared AI workflows ([#1150](https://github.com/dryvist/ansible-proxmox-apps/issues/1150)) ([71d8ea9](https://github.com/dryvist/ansible-proxmox-apps/commit/71d8ea94a89dd58bdc8f80c4f3e6c54808c820ab))
* **postgres:** restart the cluster when it comes up bound loopback-only ([#1147](https://github.com/dryvist/ansible-proxmox-apps/issues/1147)) ([eca7f5f](https://github.com/dryvist/ansible-proxmox-apps/commit/eca7f5f3d65bdd9067c88c66e73a76b8c3a3a70f))

## [3.0.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v3.0.0...v3.0.1) (2026-07-20)


### Bug Fixes

* **cribl_stream:** redeploy outputs.yml when a per-index output is missing ([#1146](https://github.com/dryvist/ansible-proxmox-apps/issues/1146)) ([c0c8efd](https://github.com/dryvist/ansible-proxmox-apps/commit/c0c8efdc8f7d7872416ff41794b1e5254027e9a1))
* **openbao:** let read tokens see code-scanning and Dependabot alerts ([#1142](https://github.com/dryvist/ansible-proxmox-apps/issues/1142)) ([9ec5958](https://github.com/dryvist/ansible-proxmox-apps/commit/9ec595870c76fbf9ab1988b0d0ae5ce3d87cd355))
* **postgres:** fail the converge when the cluster is loopback-only ([#1143](https://github.com/dryvist/ansible-proxmox-apps/issues/1143)) ([e8399bf](https://github.com/dryvist/ansible-proxmox-apps/commit/e8399bf4282bde5583ae88d95fa33a27137a66b4))

## [3.0.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v2.12.0...v3.0.0) (2026-07-20)


### ⚠ BREAKING CHANGES

* **openbao:** converging the openbao role now requires OPENBAO_GITHUB_WRITE_REPOS in the environment. Without it the github-write policy is rewritten to allow no repositories.

### Features

* **cribl_stream:** add hermes_agent syslog input type ([#1137](https://github.com/dryvist/ansible-proxmox-apps/issues/1137)) ([6b2fda3](https://github.com/dryvist/ansible-proxmox-apps/commit/6b2fda31d57a747841131f1c7af0987ad049956f))


### Bug Fixes

* **openbao:** source github-write allowlist from the iac secret store ([#1136](https://github.com/dryvist/ansible-proxmox-apps/issues/1136)) ([f7106c9](https://github.com/dryvist/ansible-proxmox-apps/commit/f7106c9ea8f515f1227e48e8e80b8b2c679d4eea))

## [2.12.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v2.11.0...v2.12.0) (2026-07-20)


### Features

* **nautobot:** repeatable read-only drift report (Nautobot vs sources) ([#977](https://github.com/dryvist/ansible-proxmox-apps/issues/977)) ([#1113](https://github.com/dryvist/ansible-proxmox-apps/issues/1113)) ([75e10d4](https://github.com/dryvist/ansible-proxmox-apps/commit/75e10d4df4e3f36489016d86ada3be33047c4175))
* **zammad:** wire built-in AI at the LLM router + ITSM tunings ([740b985](https://github.com/dryvist/ansible-proxmox-apps/commit/740b985ca1c698e1d389fa2745ca7b14949b0b53))


### Bug Fixes

* **apps:** self-healing restart policy + bao-first vikunja jwt/admin ([#1117](https://github.com/dryvist/ansible-proxmox-apps/issues/1117)) ([9fe980b](https://github.com/dryvist/ansible-proxmox-apps/commit/9fe980b96e32a992a11a54a29540e04a63a43654))
* **nautobot:** dedupe tag ensure calls; null-safe seed defaults ([#1132](https://github.com/dryvist/ansible-proxmox-apps/issues/1132)) ([80af7bd](https://github.com/dryvist/ansible-proxmox-apps/commit/80af7bd784c0f72b0bcab92e28e3125ebf54ad45))
* **nautobot:** role-managed read-only inventory token via OpenBao ([#1006](https://github.com/dryvist/ansible-proxmox-apps/issues/1006)) ([#1111](https://github.com/dryvist/ansible-proxmox-apps/issues/1111)) ([9ba031d](https://github.com/dryvist/ansible-proxmox-apps/commit/9ba031d90a33e4462a241666b6c675e31b34bb38))
* **nautobot:** sync guest tags so GraphQL inventory groups populate ([#1008](https://github.com/dryvist/ansible-proxmox-apps/issues/1008)) ([#1110](https://github.com/dryvist/ansible-proxmox-apps/issues/1110)) ([4683570](https://github.com/dryvist/ansible-proxmox-apps/commit/468357010271dc9f5e7cf90d47563af3a874df38))
* **zammad:** reconcile ticket-template and KB-answer drift on converge ([c7a29ab](https://github.com/dryvist/ansible-proxmox-apps/commit/c7a29aba3b9fb57a6d1139b38c6cdafd9e4f907e))

## [2.11.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v2.10.0...v2.11.0) (2026-07-18)


### Features

* **zammad:** configure AI provider on Hermes' brain (LiteLLM router) ([2116d49](https://github.com/dryvist/ansible-proxmox-apps/commit/2116d49e35a116b01d68663dc9b5d8ca8e2efaae))

## [2.10.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v2.9.0...v2.10.0) (2026-07-18)


### Features

* **openbao:** add read-only ai-public AppRole for the fabric-brain runtime domain ([#1108](https://github.com/dryvist/ansible-proxmox-apps/issues/1108)) ([ac62499](https://github.com/dryvist/ansible-proxmox-apps/commit/ac62499c08472a3fc6ba07b1e5e52d1d8866306c))
* **openbao:** per-repo GitHub write minting + unreachable first-config fix ([#1089](https://github.com/dryvist/ansible-proxmox-apps/issues/1089)) ([6ffdd53](https://github.com/dryvist/ansible-proxmox-apps/commit/6ffdd538b5b7775821c7710363db8ed1680a1ddc)), closes [#1079](https://github.com/dryvist/ansible-proxmox-apps/issues/1079)
* **zammad:** make the incident seed independently taggable ([#1090](https://github.com/dryvist/ansible-proxmox-apps/issues/1090)) ([aac2615](https://github.com/dryvist/ansible-proxmox-apps/commit/aac2615e1db61198a34d5e71caad24f0540b6dbe))


### Bug Fixes

* **openbao:** declare the file audit device in server config, drop the impossible API enable ([#1102](https://github.com/dryvist/ansible-proxmox-apps/issues/1102)) ([1ce6b02](https://github.com/dryvist/ansible-proxmox-apps/commit/1ce6b02e0d6875156059533133e9c7d3ea713bd7))
* **openbao:** grant create on the github mint paths — POST routes as CreateOperation ([#1103](https://github.com/dryvist/ansible-proxmox-apps/issues/1103)) ([b3912f0](https://github.com/dryvist/ansible-proxmox-apps/commit/b3912f084d1dcb9841ad1310098cd2119cddd734))
* **openbao:** make the file audit-device enable idempotent ([#1092](https://github.com/dryvist/ansible-proxmox-apps/issues/1092)) ([867555e](https://github.com/dryvist/ansible-proxmox-apps/commit/867555e447d05357b677df1dca512edfdd2e2a33))
* **openbao:** string-form github-write params — OpenBao ACL cannot element-match lists ([#1104](https://github.com/dryvist/ansible-proxmox-apps/issues/1104)) ([fdfc326](https://github.com/dryvist/ansible-proxmox-apps/commit/fdfc3266ef7b38cdea7bbfec5dd63dd37f4f674a))
* **postgres:** reconcile orphaned physical replication slots on the primary ([#1109](https://github.com/dryvist/ansible-proxmox-apps/issues/1109)) ([c2fe0d9](https://github.com/dryvist/ansible-proxmox-apps/commit/c2fe0d9e2d2bfd5c0a7028c438be266b15fdedd6))
* **site:** isolate independent app play failures so they cannot abort site.yml ([#1094](https://github.com/dryvist/ansible-proxmox-apps/issues/1094)) ([7d4950d](https://github.com/dryvist/ansible-proxmox-apps/commit/7d4950d8cd26d49e3867d08e496d2826a6ec655a))

## [2.9.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v2.8.0...v2.9.0) (2026-07-17)


### Features

* **agent_sandbox:** egress boundary for ad-hoc autonomous agent containers ([#1082](https://github.com/dryvist/ansible-proxmox-apps/issues/1082)) ([a4eda65](https://github.com/dryvist/ansible-proxmox-apps/commit/a4eda65e313e4d4ec6c9d80893a7a13a69eadc19))


### Bug Fixes

* **agent_sandbox:** image-default squid logging; docker group for launcher user ([#1085](https://github.com/dryvist/ansible-proxmox-apps/issues/1085)) ([21d6a18](https://github.com/dryvist/ansible-proxmox-apps/commit/21d6a187694698d867090e3c7fbaed25add6f8b2))
* **agent_sandbox:** real squid tag; gate role to the agent host only ([#1084](https://github.com/dryvist/ansible-proxmox-apps/issues/1084)) ([054bcde](https://github.com/dryvist/ansible-proxmox-apps/commit/054bcde8906c835d6fcac30601f387cb4e42d13d))
* **postgres:** create replication slots for the cluster being converged ([#1081](https://github.com/dryvist/ansible-proxmox-apps/issues/1081)) ([061f8c0](https://github.com/dryvist/ansible-proxmox-apps/commit/061f8c010ff03c2f394c9a8d9db95829465be430))
* **traefik:** honour the ingress contract health_check_path ([#1080](https://github.com/dryvist/ansible-proxmox-apps/issues/1080)) ([af10dc4](https://github.com/dryvist/ansible-proxmox-apps/commit/af10dc48aad0f92c3484c8b3fa212ab357c478d6))

## [2.8.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v2.7.0...v2.8.0) (2026-07-17)


### Features

* **openbao:** add github-read/github-admin token-provider AppRoles ([#1012](https://github.com/dryvist/ansible-proxmox-apps/issues/1012)) ([0a38b19](https://github.com/dryvist/ansible-proxmox-apps/commit/0a38b1995ea92a923861bf52f5f6dfe6f1ad19f3))
* **zammad:** seed the 10.0.1.x Default LAN delete/restore incident ([#1075](https://github.com/dryvist/ansible-proxmox-apps/issues/1075)) ([675ac28](https://github.com/dryvist/ansible-proxmox-apps/commit/675ac28345b223b8b3802c8c8a8b90f96daf1187))


### Bug Fixes

* **download_vpn:** route syslog log-shipping via LAN, not the VPN tunnel ([#1067](https://github.com/dryvist/ansible-proxmox-apps/issues/1067)) ([a2f5e2b](https://github.com/dryvist/ansible-proxmox-apps/commit/a2f5e2b07d66781e214ff785b6991b0b00b75b34))
* **download-vpn:** route syslog via /32 in main table, immune to wg-quick rule ordering ([#1073](https://github.com/dryvist/ansible-proxmox-apps/issues/1073)) ([2ce72ec](https://github.com/dryvist/ansible-proxmox-apps/commit/2ce72ec3368624e5878654eba3b2fe3b2119ff45))
* **syslog_forwarder:** set global workDirectory so imfile config validates ([#1060](https://github.com/dryvist/ansible-proxmox-apps/issues/1060)) ([570ce51](https://github.com/dryvist/ansible-proxmox-apps/commit/570ce51e507a844370833d00aae43d10252d1480))
* **traefik:** fail the converge if Traefik rejects the rendered dynamic config ([#1069](https://github.com/dryvist/ansible-proxmox-apps/issues/1069)) ([9baec18](https://github.com/dryvist/ansible-proxmox-apps/commit/9baec18788c12b3528c1126d9d91f0955282a450))
* **zammad:** SSO login as jevans, DB-password guard, self-healing restart ([#1070](https://github.com/dryvist/ansible-proxmox-apps/issues/1070)) ([8c3f107](https://github.com/dryvist/ansible-proxmox-apps/commit/8c3f107c331bd8cc2d4df86923f25c9ccb3c3756))

## [2.7.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v2.6.0...v2.7.0) (2026-07-17)


### Features

* **zammad:** add Media group for user-facing media incidents ([#1050](https://github.com/dryvist/ansible-proxmox-apps/issues/1050)) ([0b8e60a](https://github.com/dryvist/ansible-proxmox-apps/commit/0b8e60a122412841e2854180ae263b9f19a6bcb1))
* **zammad:** dedicated Hermes customer org for blast-radius isolation ([#1058](https://github.com/dryvist/ansible-proxmox-apps/issues/1058)) ([f055146](https://github.com/dryvist/ansible-proxmox-apps/commit/f0551464db72f57a3a007f38dd62cd10aa082cc4))
* **zammad:** incident custom fields + backdated history seed ([#1061](https://github.com/dryvist/ansible-proxmox-apps/issues/1061)) ([2a95170](https://github.com/dryvist/ansible-proxmox-apps/commit/2a95170c0f13f44af2b828c93d9818060b109697))
* **zammad:** seed agent overviews + document the tag taxonomy ([#1053](https://github.com/dryvist/ansible-proxmox-apps/issues/1053)) ([8a5a801](https://github.com/dryvist/ansible-proxmox-apps/commit/8a5a801ebd754bd77ae0b054ccac9401739ea70b))


### Bug Fixes

* **authelia:** make passkey enrolment reachable (two_factor policy + filesystem notifier) ([#1048](https://github.com/dryvist/ansible-proxmox-apps/issues/1048)) ([97f7885](https://github.com/dryvist/ansible-proxmox-apps/commit/97f7885467c37bbf5165a1a95d77b060c5835510))
* **configarr:** score Apple-TV audio policy on every quality profile ([#1051](https://github.com/dryvist/ansible-proxmox-apps/issues/1051)) ([872aba9](https://github.com/dryvist/ansible-proxmox-apps/commit/872aba90620202bb7d02c627118d88eea4c4b40e))
* **logging:** close media-stack gaps to Cribl/Splunk ([#1056](https://github.com/dryvist/ansible-proxmox-apps/issues/1056)) ([99553ad](https://github.com/dryvist/ansible-proxmox-apps/commit/99553adb5ec65e7f06a946239d5326f4b9108a84))
* **postgres:** bind the address the guest holds, not the one it was assigned ([#1059](https://github.com/dryvist/ansible-proxmox-apps/issues/1059)) ([9d05fae](https://github.com/dryvist/ansible-proxmox-apps/commit/9d05fae930fb90a0b5e94462a6d34a56b63c113d))

## [2.6.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v2.5.0...v2.6.0) (2026-07-17)


### Features

* **authelia:** bypass the SSO gate for token-authenticated /api paths ([#1049](https://github.com/dryvist/ansible-proxmox-apps/issues/1049)) ([f5c5600](https://github.com/dryvist/ansible-proxmox-apps/commit/f5c5600a248a71f56be6fbc78179e939cc2e3699))
* **ssh:** fail-loud cert fallback + strict pinned host-key verification ([#1046](https://github.com/dryvist/ansible-proxmox-apps/issues/1046)) ([2bc6ccf](https://github.com/dryvist/ansible-proxmox-apps/commit/2bc6ccf7e2dadf190f3a3e56efe9844f49e4e377))
* **zammad:** per-actor AI service accounts for a real audit trail ([#1044](https://github.com/dryvist/ansible-proxmox-apps/issues/1044)) ([3c5256f](https://github.com/dryvist/ansible-proxmox-apps/commit/3c5256f0fb7c386c0eafa6fd5104ce26022c0135))


### Bug Fixes

* **authelia:** disable notifier startup check to survive transient SMTP/DNS outage ([#1047](https://github.com/dryvist/ansible-proxmox-apps/issues/1047)) ([510b640](https://github.com/dryvist/ansible-proxmox-apps/commit/510b64067584ed595e3615a7c934dd2fa59275c2))
* **technitium:** stop minting a new permanent API token every converge ([#1040](https://github.com/dryvist/ansible-proxmox-apps/issues/1040)) ([6071f19](https://github.com/dryvist/ansible-proxmox-apps/commit/6071f195e16c23d13c6d653ae4c2d1311a417a5a))

## [2.5.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v2.4.0...v2.5.0) (2026-07-17)


### Features

* **authelia:** passkey-first SSO role + Traefik forwardAuth gate ([#1038](https://github.com/dryvist/ansible-proxmox-apps/issues/1038)) ([2688acc](https://github.com/dryvist/ansible-proxmox-apps/commit/2688acca6ab90da0f93a04039998b5c63e40907c))
* **postgres:** pgvector support + dedicated ai-VLAN memory cluster wiring ([#1035](https://github.com/dryvist/ansible-proxmox-apps/issues/1035)) ([2216b86](https://github.com/dryvist/ansible-proxmox-apps/commit/2216b8692f11f9f53eaeed183c9a491783893159))
* **postgres:** write backups to an offsite repo2 natively ([#1029](https://github.com/dryvist/ansible-proxmox-apps/issues/1029)) ([d70a06f](https://github.com/dryvist/ansible-proxmox-apps/commit/d70a06ffb42de08ae2faa08862fd7f2ae927c687))
* **ssh_ca_trust:** opt splunk_vms + docker_vms into SSH CA trust ([#1039](https://github.com/dryvist/ansible-proxmox-apps/issues/1039)) ([4eea8b5](https://github.com/dryvist/ansible-proxmox-apps/commit/4eea8b5d6a4530f33517857fb0ff61a4d09333e0))
* **zammad:** seed the org + incident groups and make the hermes token usable ([#1022](https://github.com/dryvist/ansible-proxmox-apps/issues/1022)) ([903ab10](https://github.com/dryvist/ansible-proxmox-apps/commit/903ab1067c268133412f05eadb13ff2ce73368b4))


### Bug Fixes

* **postgres:** name the pgBackRest stanza for the host, not the cluster ([#1036](https://github.com/dryvist/ansible-proxmox-apps/issues/1036)) ([ca059f0](https://github.com/dryvist/ansible-proxmox-apps/commit/ca059f06178c08be714da2b84d7ccb3bb5ffb850))
* **vikunja:** track the postgres primary-host cutover switch ([#1032](https://github.com/dryvist/ansible-proxmox-apps/issues/1032)) ([33e9369](https://github.com/dryvist/ansible-proxmox-apps/commit/33e9369c7f4afbec57fa5f8d71d21b17784a5012))

## [2.4.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v2.3.0...v2.4.0) (2026-07-17)


### Features

* **ssh_ca_trust:** roll out OpenBao SSH CA trust to the vms class ([#1025](https://github.com/dryvist/ansible-proxmox-apps/issues/1025)) ([0f0f75b](https://github.com/dryvist/ansible-proxmox-apps/commit/0f0f75b1a2ddf93df8000d023cca616c86ab31cc))

## [2.3.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v2.2.0...v2.3.0) (2026-07-17)


### Features

* **openbao:** generate the shared-apps postgres replication credential ([#1005](https://github.com/dryvist/ansible-proxmox-apps/issues/1005)) ([026bfb7](https://github.com/dryvist/ansible-proxmox-apps/commit/026bfb7e7e544c55d7ab421fde59b207bc28a891))
* **ssh_ca_trust:** trust the OpenBao SSH client CA on VMs + cert-mint runner ([#976](https://github.com/dryvist/ansible-proxmox-apps/issues/976)) ([8277455](https://github.com/dryvist/ansible-proxmox-apps/commit/8277455c2f456bee72efb9cc5b9a059909d48633))


### Bug Fixes

* **site:** OpenBao secrets pre-fetch must run on every tagged converge ([#1007](https://github.com/dryvist/ansible-proxmox-apps/issues/1007)) ([2a86640](https://github.com/dryvist/ansible-proxmox-apps/commit/2a86640e7542e74aebedda93aaa69277e2214572))
* **technitium:** converge onto the apt .NET layout, gate the binary swap, pin the official Log Exporter ([#1019](https://github.com/dryvist/ansible-proxmox-apps/issues/1019)) ([f977995](https://github.com/dryvist/ansible-proxmox-apps/commit/f9779955acdbd505738bb9e8ca12cfc7508a04ce))
* **technitium:** read the running version from session/get, not login ([#1003](https://github.com/dryvist/ansible-proxmox-apps/issues/1003)) ([f5f3ffe](https://github.com/dryvist/ansible-proxmox-apps/commit/f5f3ffe341a8dc859d4915a82e2d933b5e8eb2d2))
* **zammad:** build the schema before seeding on first configure ([#1010](https://github.com/dryvist/ansible-proxmox-apps/issues/1010)) ([e4e0598](https://github.com/dryvist/ansible-proxmox-apps/commit/e4e0598ef993230451ff9422f0797eca621c3a92))

## [2.2.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v2.1.0...v2.2.0) (2026-07-16)


### Features

* **inventory:** add opt-in Nautobot GraphQL dynamic inventory ([#992](https://github.com/dryvist/ansible-proxmox-apps/issues/992)) ([4714cb1](https://github.com/dryvist/ansible-proxmox-apps/commit/4714cb135ddf89975acb5408311342e1610775f2))
* **object_storage:** add private versioned dryvist-homelab-backups bucket ([#990](https://github.com/dryvist/ansible-proxmox-apps/issues/990)) ([d5bed93](https://github.com/dryvist/ansible-proxmox-apps/commit/d5bed93e8d06a09e7a986a23f7f1c00580cd3c5f))
* **postgres:** add pgBackRest WAL archiving + base backups to S3 (PITR) ([#989](https://github.com/dryvist/ansible-proxmox-apps/issues/989)) ([9db4a48](https://github.com/dryvist/ansible-proxmox-apps/commit/9db4a4824b341b6fe5cceda08932da52f750df07))
* **zammad:** publish MCP connection to OpenBao secret/ai/mcp/zammad ([#986](https://github.com/dryvist/ansible-proxmox-apps/issues/986)) ([9468c4c](https://github.com/dryvist/ansible-proxmox-apps/commit/9468c4c0c85a0c349fb61d25dd8229eda9c09821))

## [2.1.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v2.0.0...v2.1.0) (2026-07-16)


### Features

* **llm_router:** add deepseek-v4-flash OpenRouter alias; bump hermes bundle to v0.4.0 ([#991](https://github.com/dryvist/ansible-proxmox-apps/issues/991)) ([9e03d2e](https://github.com/dryvist/ansible-proxmox-apps/commit/9e03d2e4a08fe1e70ef2d5cffa3795d2627fceae))

## [2.0.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.113.0...v2.0.0) (2026-07-16)


### ⚠ BREAKING CHANGES

* **llm_router:** delete the daily brain-rotation and night-cluster machinery ([#964](https://github.com/dryvist/ansible-proxmox-apps/issues/964))

### Features

* **llamaindex:** build a Qdrant RAG index from the docs llms.txt exports ([#965](https://github.com/dryvist/ansible-proxmox-apps/issues/965)) ([25864e4](https://github.com/dryvist/ansible-proxmox-apps/commit/25864e497215d7a5bceb9510b69d10f61d501c38))
* **llm_router:** delete the daily brain-rotation and night-cluster machinery ([#964](https://github.com/dryvist/ansible-proxmox-apps/issues/964)) ([a27b87a](https://github.com/dryvist/ansible-proxmox-apps/commit/a27b87ad9afb6edd49f3abb1e6a1bc41b4048242))
* **openbao:** provision apps read tier for vikunja + namespaced zammad fields ([#979](https://github.com/dryvist/ansible-proxmox-apps/issues/979)) ([0a23972](https://github.com/dryvist/ansible-proxmox-apps/commit/0a2397280ae7e320f6b13e9aebc81bf85d2cec9e))
* **openbao:** SSH client CA — builtin engine, per-principal-class signing roles ([#969](https://github.com/dryvist/ansible-proxmox-apps/issues/969)) ([8837f11](https://github.com/dryvist/ansible-proxmox-apps/commit/8837f11d23e6a811c2289b442a408c244fae5486))
* **postgres:** add streaming replication with a single-switch primary cutover ([#983](https://github.com/dryvist/ansible-proxmox-apps/issues/983)) ([b9fc927](https://github.com/dryvist/ansible-proxmox-apps/commit/b9fc927984c5b8f2be08e4b2828f8dd5afcc379e))
* **vikunja:** mint MCP service-user API tokens and publish to OpenBao ([#980](https://github.com/dryvist/ansible-proxmox-apps/issues/980)) ([7851ecc](https://github.com/dryvist/ansible-proxmox-apps/commit/7851ecc72d4aa4f5ed6a46a17e937ebc9349f60f))


### Bug Fixes

* **hermes_agent:** controller bundle tasks must unset the ansible_become var ([#972](https://github.com/dryvist/ansible-proxmox-apps/issues/972)) ([5a95f6d](https://github.com/dryvist/ansible-proxmox-apps/commit/5a95f6d67ec1ade7924f197f76bf7b7f157114c1))
* **zammad:** resolve real runtime deps when configuring the unpacked package ([#973](https://github.com/dryvist/ansible-proxmox-apps/issues/973)) ([9f97fb9](https://github.com/dryvist/ansible-proxmox-apps/commit/9f97fb9e47bd53c427ddbffcb9f8c02d88786d64))
* **zammad:** strip the deb auto-config's transport-SSL keystore entries ([#970](https://github.com/dryvist/ansible-proxmox-apps/issues/970)) ([142ac3f](https://github.com/dryvist/ansible-proxmox-apps/commit/142ac3f9e76b5dfa1df0cf1bb481850998d4e9c4))
* **zammad:** use the apt module's fixed state instead of raw apt-get ([#982](https://github.com/dryvist/ansible-proxmox-apps/issues/982)) ([3decccc](https://github.com/dryvist/ansible-proxmox-apps/commit/3decccce6ebed6698da46723bab73650cee27aed))

## [1.113.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.112.0...v1.113.0) (2026-07-16)


### Features

* **hermes_agent:** calm the cron fleet — hourly triage, daily digest, staggered ([#959](https://github.com/dryvist/ansible-proxmox-apps/issues/959)) ([b5a3154](https://github.com/dryvist/ansible-proxmox-apps/commit/b5a31541ec260d9c408f21fc999e0c29668e228c))
* **hermes_agent:** consume skills + SOUL from pinned nix-hermes bundle ([#958](https://github.com/dryvist/ansible-proxmox-apps/issues/958)) ([df5067f](https://github.com/dryvist/ansible-proxmox-apps/commit/df5067fcfef5e29c01120e8014f0b09406c0fc1e))
* OpenRouter egress tier via llm_router with per-model keys ([#957](https://github.com/dryvist/ansible-proxmox-apps/issues/957)) ([07f35c8](https://github.com/dryvist/ansible-proxmox-apps/commit/07f35c80de9f01778f3cbd8765061a50f31e5c99))


### Bug Fixes

* **hermes_agent:** hourly digest heartbeat per operator law ([#963](https://github.com/dryvist/ansible-proxmox-apps/issues/963)) ([c83ac76](https://github.com/dryvist/ansible-proxmox-apps/commit/c83ac76c96fc360c977ef3c945e783f987fe41fd))
* **zammad:** restate path.data/path.logs in the managed elasticsearch.yml ([#960](https://github.com/dryvist/ansible-proxmox-apps/issues/960)) ([4794d71](https://github.com/dryvist/ansible-proxmox-apps/commit/4794d71aa789bb1660b8b924846a0571cf492d3c))

## [1.112.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.111.0...v1.112.0) (2026-07-16)


### Features

* **openbao:** add apps read AppRole for the shared-Postgres app tier ([#952](https://github.com/dryvist/ansible-proxmox-apps/issues/952)) ([0ed9b88](https://github.com/dryvist/ansible-proxmox-apps/commit/0ed9b88251caeb12ec98df8d86b7da05ab676454))
* **openbao:** grant ansible-converge exact-path write to ai/mcp/splunk ([#950](https://github.com/dryvist/ansible-proxmox-apps/issues/950)) ([cfaef7b](https://github.com/dryvist/ansible-proxmox-apps/commit/cfaef7b1f1c674e460dea11683f734dc3041cdc8))


### Bug Fixes

* **hermes_agent:** declare context_length as the served window, not half-native ([#949](https://github.com/dryvist/ansible-proxmox-apps/issues/949)) ([680584e](https://github.com/dryvist/ansible-proxmox-apps/commit/680584e6d00773d0377075f5f8d9131a2ced0221))
* **hermes_agent:** pin compression summary_model to a &gt;=64K-window deployment ([#946](https://github.com/dryvist/ansible-proxmox-apps/issues/946)) ([bb7b4c6](https://github.com/dryvist/ansible-proxmox-apps/commit/bb7b4c66afcefea1353c5774c0c76de9eb86a72f))
* **hermes_agent:** scope the verify-gate journal read to the current gateway start ([#947](https://github.com/dryvist/ansible-proxmox-apps/issues/947)) ([7ca812c](https://github.com/dryvist/ansible-proxmox-apps/commit/7ca812cf5bcf4605c53435d3178dade11d9a3977))
* **hermes:** detect 200-wrapped brain errors and degrade instead of dying ([#939](https://github.com/dryvist/ansible-proxmox-apps/issues/939)) ([c8ec206](https://github.com/dryvist/ansible-proxmox-apps/commit/c8ec20634c1edd8b6b0b61ed74c206b2cbfdd200))
* **llm_router:** disable rotation fallback below the primary's context floor ([#954](https://github.com/dryvist/ansible-proxmox-apps/issues/954)) ([16147d3](https://github.com/dryvist/ansible-proxmox-apps/commit/16147d39d4b60ff9050536ca2ad1d721510de61c))
* **llm_router:** restore OptiQ as the fleet brain — stock twin serves below Hermes' context floor ([#948](https://github.com/dryvist/ansible-proxmox-apps/issues/948)) ([2804efe](https://github.com/dryvist/ansible-proxmox-apps/commit/2804efef2d1a52fd48a6034603360ba56bb5fd67))

## [1.111.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.110.0...v1.111.0) (2026-07-16)


### Features

* **openbao:** add shared Splunk MCP secret contract ([0168d32](https://github.com/dryvist/ansible-proxmox-apps/commit/0168d327d195ae499d5affea3483c87883f9c568))
* **openbao:** human-gated ai-apply-&lt;domain&gt; + ai-admin access tiers ([#931](https://github.com/dryvist/ansible-proxmox-apps/issues/931)) ([874a0e8](https://github.com/dryvist/ansible-proxmox-apps/commit/874a0e84e332014662713273986ac967bfcbe0be))


### Bug Fixes

* **openbao:** pin apply-tier token_max_ttl and repair contract test ([#940](https://github.com/dryvist/ansible-proxmox-apps/issues/940)) ([bd0718a](https://github.com/dryvist/ansible-proxmox-apps/commit/bd0718a55d3c9dbf0273b0ba1220697e014c1dcd))
* **sonarr:** retry transient upstream downloads ([c85e496](https://github.com/dryvist/ansible-proxmox-apps/commit/c85e496d6e25d93dd5216f68068905d18a7b2b05))

## [1.110.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.109.0...v1.110.0) (2026-07-14)


### Features

* **openbao:** add least-privilege llm-gate AppRole + policy ([#925](https://github.com/dryvist/ansible-proxmox-apps/issues/925)) ([6e3e19a](https://github.com/dryvist/ansible-proxmox-apps/commit/6e3e19aec51ad9952ac67065735a691f03a572aa))
* **openbao:** reproduce openbao-iac-admin AWS broker role in IaC ([#924](https://github.com/dryvist/ansible-proxmox-apps/issues/924)) ([51330ef](https://github.com/dryvist/ansible-proxmox-apps/commit/51330ef7180c56f703766cd877aa7d76a39d795b))


### Bug Fixes

* **llm_router:** give the ai-default rotation alias its own repetition_penalty ([9ca45f2](https://github.com/dryvist/ansible-proxmox-apps/commit/9ca45f2bc2178d8ebb7acc90017d7e9dab4d9169))
* **llm_router:** make stock 35B the fleet brain, 80B for deep escalation only ([#915](https://github.com/dryvist/ansible-proxmox-apps/issues/915)) ([0baaf22](https://github.com/dryvist/ansible-proxmox-apps/commit/0baaf22ef0ae3d0663ee913c464110e859a4708f))
* **llm_router:** repetition_penalty guard on the ai-default rotation alias ([9be4480](https://github.com/dryvist/ansible-proxmox-apps/commit/9be4480023b81a8a2cbe9b875ed787c9fda6a65e))
* **openbao:** bind Terrakube JWT roles to the real org name ([#927](https://github.com/dryvist/ansible-proxmox-apps/issues/927)) ([55473b4](https://github.com/dryvist/ansible-proxmox-apps/commit/55473b45a99b1f810bae1111e4b24cba3920788d))
* **openbao:** coerce -e-overridable bool conditionals with | bool ([#918](https://github.com/dryvist/ansible-proxmox-apps/issues/918)) ([cd590ea](https://github.com/dryvist/ansible-proxmox-apps/commit/cd590eaa8bbc19f09bd43ebbb0061e2a0459a8e9))
* **openbao:** use PROXMOX_SUBDOMAIN for the Terrakube JWT issuer ([#922](https://github.com/dryvist/ansible-proxmox-apps/issues/922)) ([8dce882](https://github.com/dryvist/ansible-proxmox-apps/commit/8dce8826973a40150cbff1a62ea0c866350629ec))
* **openproject:** pin AIO image to 14, block auto major bumps ([#929](https://github.com/dryvist/ansible-proxmox-apps/issues/929)) ([00533eb](https://github.com/dryvist/ansible-proxmox-apps/commit/00533ebb70781ac048f7e1adbb8eaa1ed8e6d9c9)), closes [#928](https://github.com/dryvist/ansible-proxmox-apps/issues/928)

## [1.109.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.108.0...v1.109.0) (2026-07-13)


### Features

* consume Terrakube inventory and provision OpenBao identities ([#895](https://github.com/dryvist/ansible-proxmox-apps/issues/895)) ([8f3528f](https://github.com/dryvist/ansible-proxmox-apps/commit/8f3528f4e2a994b45eb8c0cc2b9d68aca8cb7a8d))
* **openbao:** AWS secrets engine for dynamic tf-proxmox STS creds ([#908](https://github.com/dryvist/ansible-proxmox-apps/issues/908)) ([9b09e11](https://github.com/dryvist/ansible-proxmox-apps/commit/9b09e11a678abf7e9779728ba8804938f4e5e11b))


### Bug Fixes

* **llm_router:** point ai-default at 80B while OptiQ engine bug is open ([#913](https://github.com/dryvist/ansible-proxmox-apps/issues/913)) ([09c7fff](https://github.com/dryvist/ansible-proxmox-apps/commit/09c7fff87df6dfe048c9036497c103ba8ced20b3))

## [1.108.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.107.0...v1.108.0) (2026-07-13)


### Features

* **hermes_agent:** add read-only github-triage monitoring cron ([#892](https://github.com/dryvist/ansible-proxmox-apps/issues/892)) ([9730ed2](https://github.com/dryvist/ansible-proxmox-apps/commit/9730ed231dda5af655f71105f0834ce1c42dd33a))


### Bug Fixes

* **llm_router:** add repetition_penalty guardrail to 80B deep-brain aliases ([#891](https://github.com/dryvist/ansible-proxmox-apps/issues/891)) ([f5bd1d2](https://github.com/dryvist/ansible-proxmox-apps/commit/f5bd1d2b3e0dedb500a7d4d8c7cc5c1098c68a24))

## [1.107.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.106.0...v1.107.0) (2026-07-13)


### Features

* **hermes_agent:** cap inbound job-API concurrency from the measured envelope ([#876](https://github.com/dryvist/ansible-proxmox-apps/issues/876)) ([e4bd529](https://github.com/dryvist/ansible-proxmox-apps/commit/e4bd529abb2cd8b1aa5e2d2d3b9bcf4c0b347dc0))
* **hermes_agent:** runner-enforced per-job-class tool policy (H-17) ([#877](https://github.com/dryvist/ansible-proxmox-apps/issues/877)) ([c2252a4](https://github.com/dryvist/ansible-proxmox-apps/commit/c2252a4f90edf98809cfeeb1f926825f02a6be91))
* **hermes_agent:** version the graded curriculum as executable job definitions (H-9) ([#878](https://github.com/dryvist/ansible-proxmox-apps/issues/878)) ([b04cbec](https://github.com/dryvist/ansible-proxmox-apps/commit/b04cbecf330d4fca9b9ec477903c5542c845e4fa))
* **llm_router:** encode escalation rubric v1 as config data + deep-analysis tier alias ([#879](https://github.com/dryvist/ansible-proxmox-apps/issues/879)) ([d4afafb](https://github.com/dryvist/ansible-proxmox-apps/commit/d4afafb57ddc407dcad4cbe948edc840637824ae))
* **openbao:** add independent AWS and GitHub service engines ([#882](https://github.com/dryvist/ansible-proxmox-apps/issues/882)) ([39fda3c](https://github.com/dryvist/ansible-proxmox-apps/commit/39fda3cef0a49988bbdf0e51aed3dac8e037022e))


### Bug Fixes

* **openbao:** verify rendered policy boundary ([#883](https://github.com/dryvist/ansible-proxmox-apps/issues/883)) ([10d9cef](https://github.com/dryvist/ansible-proxmox-apps/commit/10d9cef4b2952fe1c100a45828e3c2f14ca37944))

## [1.106.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.105.0...v1.106.0) (2026-07-12)


### Features

* add zammad ITSM role (incident-management system of record) ([#852](https://github.com/dryvist/ansible-proxmox-apps/issues/852)) ([0b3a173](https://github.com/dryvist/ansible-proxmox-apps/commit/0b3a173b3099a70baa9e2c2629a5b8f7ab69896a))
* **agentgateway_docker:** front LangGraph A2A endpoint through the gateway ([#856](https://github.com/dryvist/ansible-proxmox-apps/issues/856)) ([ef04227](https://github.com/dryvist/ansible-proxmox-apps/commit/ef04227af45335ae43c1e94ab10f2d5704e8aa8b))
* **hermes_agent:** enable inbound job-submission API (api_server platform) ([#861](https://github.com/dryvist/ansible-proxmox-apps/issues/861)) ([257702b](https://github.com/dryvist/ansible-proxmox-apps/commit/257702b719add7258ef7d67772c74119367bed31))
* **hermes_agent:** enable inbound webhook receiver (event-driven trigger) ([#860](https://github.com/dryvist/ansible-proxmox-apps/issues/860)) ([1c99947](https://github.com/dryvist/ansible-proxmox-apps/commit/1c999479edebc3f35c7caf01692bec4f59edbb9e))
* **hermes_agent:** manage SOUL.md with the shared behavioral base + Hermes variant ([a59d8da](https://github.com/dryvist/ansible-proxmox-apps/commit/a59d8da8e24f0791644c1acc4885aca64d1a95cc))
* **hermes_agent:** manage SOUL.md with the shared behavioral base + Hermes variant ([4e837e2](https://github.com/dryvist/ansible-proxmox-apps/commit/4e837e2d30e7209822b394c863a2b6f22dd50da9))
* **hermes_agent:** pre-staged maintenance window (zero-alert planned outages) ([#862](https://github.com/dryvist/ansible-proxmox-apps/issues/862)) ([89d97b4](https://github.com/dryvist/ansible-proxmox-apps/commit/89d97b408c40615d2824cff92ee81dd574f450c1))
* **hermes_agent:** watchdog to pause cron fleet + alert once on brain outage ([#859](https://github.com/dryvist/ansible-proxmox-apps/issues/859)) ([36bc3df](https://github.com/dryvist/ansible-proxmox-apps/commit/36bc3df942958528264a70d63811fff1de24813b))
* **hermes:** add cluster-window pause/resume playbooks ([#867](https://github.com/dryvist/ansible-proxmox-apps/issues/867)) ([1a8d9e5](https://github.com/dryvist/ansible-proxmox-apps/commit/1a8d9e5bc6c6acd419ab4a862d72bcd4bad9b2f5))
* **hermes:** open + document incidents in Zammad from splunk-monitor ([#853](https://github.com/dryvist/ansible-proxmox-apps/issues/853)) ([c7f86d6](https://github.com/dryvist/ansible-proxmox-apps/commit/c7f86d6db5a4b315d166a588557a5d52fb5d8121))
* **llm_router:** absorb serving-tier 429s with retry-backoff, no cooldown ([#863](https://github.com/dryvist/ansible-proxmox-apps/issues/863)) ([3f5caae](https://github.com/dryvist/ansible-proxmox-apps/commit/3f5caae396d52bd26435ebf3adf30ae7da7dfc9a))
* **nautobot:** env-wired export bucket + optional S3 endpoint/creds ([#138](https://github.com/dryvist/ansible-proxmox-apps/issues/138)) ([ce10193](https://github.com/dryvist/ansible-proxmox-apps/commit/ce101931d5c25899edfe42fff8c55118339e115f))
* **nautobot:** fold tofu inventory into seed + SSoT virtualization job ([#138](https://github.com/dryvist/ansible-proxmox-apps/issues/138)) ([1e0c653](https://github.com/dryvist/ansible-proxmox-apps/commit/1e0c6534053b9b83c4d124fb7f6fa99d88f05c3e))
* **nautobot:** real device-onboarding wiring — SecretsGroup, sync schedule ([#138](https://github.com/dryvist/ansible-proxmox-apps/issues/138)) ([76822d2](https://github.com/dryvist/ansible-proxmox-apps/commit/76822d251e57d8ae18da50d63ccfaebdb9580667))
* **nautobot:** run SSoT seed jobs (+ optional export) in the converge ([#138](https://github.com/dryvist/ansible-proxmox-apps/issues/138)) ([a93d5e7](https://github.com/dryvist/ansible-proxmox-apps/commit/a93d5e777a8e3b210538107e3fa909f9c17bbfc1))
* **openbao:** add apps-seed AppRole for automated secret/apps/* writes ([#857](https://github.com/dryvist/ansible-proxmox-apps/issues/857)) ([ddbae3f](https://github.com/dryvist/ansible-proxmox-apps/commit/ddbae3f1568ab61a11dd577aac815bf55aa840b6))
* **openbao:** add AWS secrets engine for dynamic tf-proxmox STS creds ([#869](https://github.com/dryvist/ansible-proxmox-apps/issues/869)) ([7ad589b](https://github.com/dryvist/ansible-proxmox-apps/commit/7ad589bd6b860409e36eb46cd6ede034c7c3ac3b))
* **openbao:** seed vikunja MCP tokens into secret/apps/vikunja ([#849](https://github.com/dryvist/ansible-proxmox-apps/issues/849)) ([1500d0e](https://github.com/dryvist/ansible-proxmox-apps/commit/1500d0e78bce77d76e026bc6e83b3797b20ee137))
* **postgres:** standby pull trust + dr_restore path (DB DR Standard) ([be34ede](https://github.com/dryvist/ansible-proxmox-apps/commit/be34ede8352640caab572da6e86ca1c6c5a7bc78))
* **vikunja:** tiered service accounts for API automation ([96bf70a](https://github.com/dryvist/ansible-proxmox-apps/commit/96bf70afe06b5fb9870020a97725b9485169135c))


### Bug Fixes

* address PR [#868](https://github.com/dryvist/ansible-proxmox-apps/issues/868) review findings before develop→main promotion ([333dcea](https://github.com/dryvist/ansible-proxmox-apps/commit/333dceaa208ef9095345361969f692d835135430))
* **addressing:** FQDN-first — eliminate IP variables from app configs ([191ec89](https://github.com/dryvist/ansible-proxmox-apps/commit/191ec89e2f8b09cedd0f31ff94ad5b01b17df45d))
* **hermes_agent:** SOUL.md banner as HTML comment, not a markdown heading ([9492065](https://github.com/dryvist/ansible-proxmox-apps/commit/94920658aa01c9d485c43b03b40834ab9df195d8))
* **lint:** yaml document start on the canonical markdownlint config ([ee8f999](https://github.com/dryvist/ansible-proxmox-apps/commit/ee8f99982aa30cba01c4f61db7719b3989a3b385))
* **nautobot:** boolean when on the guest fold (ansible-core 2.19+) ([0ed6fc5](https://github.com/dryvist/ansible-proxmox-apps/commit/0ed6fc51b48af7eba156c34b72306b359bc21bc3)), closes [#138](https://github.com/dryvist/ansible-proxmox-apps/issues/138)
* **nautobot:** drop invalid approval_required from ScheduledJob create ([2c6ee1a](https://github.com/dryvist/ansible-proxmox-apps/commit/2c6ee1abba7e4b38ba8ef15a20d66823f9fa62da)), closes [#138](https://github.com/dryvist/ansible-proxmox-apps/issues/138)
* **nautobot:** resolve fixed-ips reservations against the live shape ([#138](https://github.com/dryvist/ansible-proxmox-apps/issues/138)) ([8999df5](https://github.com/dryvist/ansible-proxmox-apps/commit/8999df59aaabfd6b5e0764425fac6eefbdcccbd7))
* **nautobot:** restart worker before enqueuing seed/export jobs ([#858](https://github.com/dryvist/ansible-proxmox-apps/issues/858)) ([fdf3780](https://github.com/dryvist/ansible-proxmox-apps/commit/fdf3780d7b13c7bb3b321d24304d62150e2314e0)), closes [#138](https://github.com/dryvist/ansible-proxmox-apps/issues/138)
* **nautobot:** seed load completeness — nodes path, dryrun, worker env, S3 path-style ([#138](https://github.com/dryvist/ansible-proxmox-apps/issues/138)) ([4057b47](https://github.com/dryvist/ansible-proxmox-apps/commit/4057b47b75290151c9fabd54ffb64586ca243c6c))
* **postgres:** install rsync — the standby pull needs it on the source ([3ee1230](https://github.com/dryvist/ansible-proxmox-apps/commit/3ee12305e098a8b6f0508b88809f3f4375b6555e)), closes [#138](https://github.com/dryvist/ansible-proxmox-apps/issues/138)
* **postgres:** var-gate dr_restore — inherited role tag defeats never ([c46b714](https://github.com/dryvist/ansible-proxmox-apps/commit/c46b714bd45f89712ed6cefe3bed290b505244bf)), closes [#138](https://github.com/dryvist/ansible-proxmox-apps/issues/138)
* revert incorrect regex_search fix in openbao AWS plugin checksum ([b4aa96a](https://github.com/dryvist/ansible-proxmox-apps/commit/b4aa96abb495f2687bcfcb04835f09d74c22ae20))

## [1.105.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.104.0...v1.105.0) (2026-07-10)


### Features

* **configarr:** prefer Apple-TV direct-play audio on Sonarr + Radarr ([#823](https://github.com/dryvist/ansible-proxmox-apps/issues/823)) ([4bb01c9](https://github.com/dryvist/ansible-proxmox-apps/commit/4bb01c9062a2f148903ddb3225a0ce7cd3ad47e4))
* **llm_router:** night-cluster brain in the large phase with solo fallback ([bae171e](https://github.com/dryvist/ansible-proxmox-apps/commit/bae171e1d6a3796b8838f93cd584b1e2e267c578))
* **llm_router:** night-cluster brain in the large phase with solo fallback ([1724702](https://github.com/dryvist/ansible-proxmox-apps/commit/1724702bdd9c580b5ed7f5fdfeb9c5aeeb811e50))


### Bug Fixes

* **rotation:** stagger per-router flips + single serving-host actuator ([#824](https://github.com/dryvist/ansible-proxmox-apps/issues/824)) ([c518c5c](https://github.com/dryvist/ansible-proxmox-apps/commit/c518c5c4a77b7a4d048c976a21472feda7e9ebb2))
* **rotation:** stagger per-router flips + single serving-host actuator ([fe9536a](https://github.com/dryvist/ansible-proxmox-apps/commit/fe9536a56a474b02b1cd5fc755e36e36269fedf2))
* **rotation:** stagger per-router flips + single serving-host actuator ([#824](https://github.com/dryvist/ansible-proxmox-apps/issues/824)) ([cd9c3f9](https://github.com/dryvist/ansible-proxmox-apps/commit/cd9c3f9b9431720e7350964e22124f5cd4bc4a60))
## [1.104.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.103.0...v1.104.0) (2026-07-09)


### Features

* **hermes:** fix memory tool via hindsight local-embedded; disable SSH password auth ([#815](https://github.com/dryvist/ansible-proxmox-apps/issues/815)) ([508d995](https://github.com/dryvist/ansible-proxmox-apps/commit/508d995362e7a6630c3c6882df32f46a23d8d017))
* **llm_router:** rotation evicts residents for a solo large phase; advertise serving windows ([#814](https://github.com/dryvist/ansible-proxmox-apps/issues/814)) ([9821a44](https://github.com/dryvist/ansible-proxmox-apps/commit/9821a4413dd12b32d101f45f785ff369d23a33c5))

## [1.103.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.102.1...v1.103.0) (2026-07-09)


### Features

* **hermes_agent,llm_router:** production-deployment guardrails for the brain fabric ([#799](https://github.com/dryvist/ansible-proxmox-apps/issues/799)) ([2f78f21](https://github.com/dryvist/ansible-proxmox-apps/commit/2f78f213284356eba14e2266095c3b942f72a795))

## [1.102.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.102.0...v1.102.1) (2026-07-09)


### Bug Fixes

* **hermes_agent:** context_length 60000 -&gt; 131072 (Hermes 64k floor; storm-era bound retired) ([#797](https://github.com/dryvist/ansible-proxmox-apps/issues/797)) ([a0b6159](https://github.com/dryvist/ansible-proxmox-apps/commit/a0b6159092391ed0d5c685001f2b08ea09e59b6c))

## [1.102.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.101.0...v1.102.0) (2026-07-08)


### Features

* **llm:** enable the daily brain rotation (next80 00:00 UTC / OptiQ 12:00 UTC) ([#795](https://github.com/dryvist/ansible-proxmox-apps/issues/795)) ([80370d9](https://github.com/dryvist/ansible-proxmox-apps/commit/80370d98aef48585d570daa8b5bdedfaca6101ae))

## [1.101.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.100.2...v1.101.0) (2026-07-08)


### Features

* **llm_router:** daily brain rotation via a stable ai-default alias ([#791](https://github.com/dryvist/ansible-proxmox-apps/issues/791)) ([0467f43](https://github.com/dryvist/ansible-proxmox-apps/commit/0467f43ecae40f24ce31466c33803df8fa781d24))

## [1.100.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.100.1...v1.100.2) (2026-07-08)


### Bug Fixes

* **hermes:** break the OptiQ tool-call loop (repetition_penalty) + stale-stream kill spiral (bounded context) ([#790](https://github.com/dryvist/ansible-proxmox-apps/issues/790)) ([b147e68](https://github.com/dryvist/ansible-proxmox-apps/commit/b147e68ce4ea8c7a1bc3d3028bb95ccd1bf57bb6))

## [1.100.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.100.0...v1.100.1) (2026-07-08)


### Bug Fixes

* **inventory:** repoint containers['object-storage'] lookups to renamed key 's3' ([#787](https://github.com/dryvist/ansible-proxmox-apps/issues/787)) ([efbb945](https://github.com/dryvist/ansible-proxmox-apps/commit/efbb945a48b5f6776a55b34ff361d4d0b19e51b5))

## [1.100.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.99.3...v1.100.0) (2026-07-08)


### Features

* **codex_runner:** bootstrap auth.json from OpenBao (create-only) ([#779](https://github.com/dryvist/ansible-proxmox-apps/issues/779)) ([8ca78cb](https://github.com/dryvist/ansible-proxmox-apps/commit/8ca78cb6ab2ac20c206fdc3ec5e2b0a83081d09e))
* **hermes_agent:** repoint brain to OptiQ-4bit 35B per agentic bench ([#778](https://github.com/dryvist/ansible-proxmox-apps/issues/778)) ([d30c73c](https://github.com/dryvist/ansible-proxmox-apps/commit/d30c73c3a6a6d96cca20dea4daecba888b5224d5))

## [1.99.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.99.2...v1.99.3) (2026-07-08)


### Bug Fixes

* **technitium_dns:** repair molecule verify fail_msg templating ([#781](https://github.com/dryvist/ansible-proxmox-apps/issues/781)) ([a9f037f](https://github.com/dryvist/ansible-proxmox-apps/commit/a9f037f95457bd98a2bb34ed53ea60c418e10cda))

## [1.99.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.99.1...v1.99.2) (2026-07-08)


### Bug Fixes

* **technitium_dns:** repair verify fail_msg after [#774](https://github.com/dryvist/ansible-proxmox-apps/issues/774) var rename ([#782](https://github.com/dryvist/ansible-proxmox-apps/issues/782)) ([9f3c226](https://github.com/dryvist/ansible-proxmox-apps/commit/9f3c226770f0c2e7f31904cedcfaccc291124baa))

## [1.99.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.99.0...v1.99.1) (2026-07-08)


### Bug Fixes

* **technitium_dns:** pin Log Exporter to the running server's app version + manage only the syslog block ([#774](https://github.com/dryvist/ansible-proxmox-apps/issues/774)) ([c5f4b97](https://github.com/dryvist/ansible-proxmox-apps/commit/c5f4b9767df3f80fde9f981fe53ecfce43a3746f))

## [1.99.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.98.0...v1.99.0) (2026-07-08)


### Features

* **llm_router:** register tuned models under alias AND physical id ([#770](https://github.com/dryvist/ansible-proxmox-apps/issues/770)) ([9157661](https://github.com/dryvist/ansible-proxmox-apps/commit/91576615e1939afffaf6431e4fe77605a116087a))

## [1.98.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.97.0...v1.98.0) (2026-07-08)


### Features

* **openbao:** least-privilege write AppRole for secret/ai/hermes ([#714](https://github.com/dryvist/ansible-proxmox-apps/issues/714)) ([f27fa4f](https://github.com/dryvist/ansible-proxmox-apps/commit/f27fa4fc3fc77e09b67f5ed37a28269c63e21a26))

## [1.97.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.96.3...v1.97.0) (2026-07-08)


### Features

* **download_vpn,servarr_wiring:** FlareSolverr for CloudFlare-gated indexers ([#765](https://github.com/dryvist/ansible-proxmox-apps/issues/765)) ([994a1e7](https://github.com/dryvist/ansible-proxmox-apps/commit/994a1e7f3a39cc381b1850d690ca7a495ef66a22))

## [1.96.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.96.2...v1.96.3) (2026-07-08)


### Bug Fixes

* **hermes:** local-grade stream timeouts + cron model-drift recovery ([#766](https://github.com/dryvist/ansible-proxmox-apps/issues/766)) ([7b30b9b](https://github.com/dryvist/ansible-proxmox-apps/commit/7b30b9b9217c3df2240642cffbe0dc7aacb2cfc1))

## [1.96.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.96.1...v1.96.2) (2026-07-08)


### Bug Fixes

* **llm_router:** raise per-attempt timeout 300s -&gt; 1200s ([#767](https://github.com/dryvist/ansible-proxmox-apps/issues/767)) ([c9844be](https://github.com/dryvist/ansible-proxmox-apps/commit/c9844be484264754f977395030ae319c0ff4ac4f))

## [1.96.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.96.0...v1.96.1) (2026-07-08)


### Bug Fixes

* **technitium_dns:** install query-log exporter from the internal https mirror + fix config schema ([#759](https://github.com/dryvist/ansible-proxmox-apps/issues/759)) ([0a95e87](https://github.com/dryvist/ansible-proxmox-apps/commit/0a95e8725703afef082f6c8e62b4f4a4e5b2d4d2))

## [1.96.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.95.0...v1.96.0) (2026-07-08)


### Features

* **llm:** blocklisted passthrough exposure + one shared default model ([#755](https://github.com/dryvist/ansible-proxmox-apps/issues/755)) ([d6e46ab](https://github.com/dryvist/ansible-proxmox-apps/commit/d6e46ab6c1ee482bdaf96de59fbb997f59ec6a6a))

## [1.95.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.94.2...v1.95.0) (2026-07-08)


### Features

* **cribl:** 4.12.2 bump + OTel routes fan-out to Langfuse AND Splunk ([#694](https://github.com/dryvist/ansible-proxmox-apps/issues/694)) ([c25e2a9](https://github.com/dryvist/ansible-proxmox-apps/commit/c25e2a9673173ce8c8f852fafbbe682b51ea64bb))

## [1.94.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.94.1...v1.94.2) (2026-07-08)


### Bug Fixes

* **hermes:** repoint brain to Qwen3.6-35B-A3B + hourly digest heartbeat ([#753](https://github.com/dryvist/ansible-proxmox-apps/issues/753)) ([6043f99](https://github.com/dryvist/ansible-proxmox-apps/commit/6043f99ed317081e1de0396b035264f599c9ed12))

## [1.94.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.94.0...v1.94.1) (2026-07-08)


### Bug Fixes

* **deps,systemd:** version ceiling + handler-driven daemon reload ([#749](https://github.com/dryvist/ansible-proxmox-apps/issues/749)) ([8ee6b8d](https://github.com/dryvist/ansible-proxmox-apps/commit/8ee6b8d3e55d8b4a4653c0dfd55751990e5c6b88))

## [1.94.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.93.2...v1.94.0) (2026-07-08)


### Features

* **servarr_wiring:** add Knaben + LimeTorrents public indexers ([#747](https://github.com/dryvist/ansible-proxmox-apps/issues/747)) ([1210776](https://github.com/dryvist/ansible-proxmox-apps/commit/121077697a37ea925c7f2e9fda76117d2fd6e277))

## [1.93.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.93.1...v1.93.2) (2026-07-08)


### Bug Fixes

* **hermes:** post Splunk cron output as fresh top-level Slack messages ([#744](https://github.com/dryvist/ansible-proxmox-apps/issues/744)) ([593f245](https://github.com/dryvist/ansible-proxmox-apps/commit/593f2459d608f436028804c9ef2beb3c3d952db9))

## [1.93.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.93.0...v1.93.1) (2026-07-08)


### Bug Fixes

* **cribl:** post HEC to the generic /services/collector endpoint ([#742](https://github.com/dryvist/ansible-proxmox-apps/issues/742)) ([9dc8096](https://github.com/dryvist/ansible-proxmox-apps/commit/9dc8096de9418e5954f50116aa7783ab202a61c6))

## [1.93.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.92.0...v1.93.0) (2026-07-08)


### Features

* **hermes:** self-directed 24/7 Splunk monitoring (skill + cron fleet) ([4e4d454](https://github.com/dryvist/ansible-proxmox-apps/commit/4e4d454af9e5bb3ff10a42e60c2cc0eb49c8e60b))

## [1.92.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.91.2...v1.92.0) (2026-07-08)


### Features

* **hermes:** wire Codex as an isolated, agent-invoked escalation tool ([47847a2](https://github.com/dryvist/ansible-proxmox-apps/commit/47847a2518e2f3d07dfdca43ea51ddde16ce93cb))

## [1.91.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.91.1...v1.91.2) (2026-07-08)


### Bug Fixes

* **haproxy:** retry service start through the boot DNS warm-up ([#738](https://github.com/dryvist/ansible-proxmox-apps/issues/738)) ([da7d1a8](https://github.com/dryvist/ansible-proxmox-apps/commit/da7d1a83623398a19bbe66224a30045a2d80869a))

## [1.91.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.91.0...v1.91.1) (2026-07-08)


### Bug Fixes

* **prometheus_stack:** variable-driven remote_write keep-list; pass pve_node_exporter ([#735](https://github.com/dryvist/ansible-proxmox-apps/issues/735)) ([5008cb6](https://github.com/dryvist/ansible-proxmox-apps/commit/5008cb63cddf1ee0e5793e115335e880e05421b0))

## [1.91.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.90.1...v1.91.0) (2026-07-08)


### Features

* **metrics:** route PVE host metrics through the prometheus remote_write leg ([#728](https://github.com/dryvist/ansible-proxmox-apps/issues/728)) ([e2ae96c](https://github.com/dryvist/ansible-proxmox-apps/commit/e2ae96c3a119c62c56f0d1c2895bbdd707779e64))

## [1.90.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.90.0...v1.90.1) (2026-07-08)


### Bug Fixes

* **cribl_edge:** logLevel is required on the prometheus input schema ([#726](https://github.com/dryvist/ansible-proxmox-apps/issues/726)) ([6a937aa](https://github.com/dryvist/ansible-proxmox-apps/commit/6a937aa1e9c2a9161d52bbd82829deff83432bcd))

## [1.90.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.89.0...v1.90.0) (2026-07-08)


### Features

* **cribl_edge:** scrape PVE node_exporter into the host_metrics index ([#724](https://github.com/dryvist/ansible-proxmox-apps/issues/724)) ([54c130d](https://github.com/dryvist/ansible-proxmox-apps/commit/54c130ded46766900f4f97541769787d5083392d))

## [1.89.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.88.0...v1.89.0) (2026-07-08)


### Features

* **hermes:** wire GH issues/projects PAT + usage skill ([#718](https://github.com/dryvist/ansible-proxmox-apps/issues/718)) ([bebf79c](https://github.com/dryvist/ansible-proxmox-apps/commit/bebf79cb1d98fb0340d884171e165bdae88513a9))

## [1.88.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.87.0...v1.88.0) (2026-07-08)


### Features

* **openbao:** reconcile ai-orchestrator write AppRole into IaC ([#716](https://github.com/dryvist/ansible-proxmox-apps/issues/716)) ([c4d059c](https://github.com/dryvist/ansible-proxmox-apps/commit/c4d059cf26e5f9ecfef8fd5a1ddf96407a2b66d7))

## [1.87.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.86.1...v1.87.0) (2026-07-08)


### Features

* **openbao:** add dedicated least-privilege hermes reader AppRole ([#707](https://github.com/dryvist/ansible-proxmox-apps/issues/707)) ([57e15a4](https://github.com/dryvist/ansible-proxmox-apps/commit/57e15a4f5ba8b7974d95b12021ffae1dda688f74))

## [1.86.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.86.0...v1.86.1) (2026-07-08)


### Bug Fixes

* **haproxy:** restart nginx with daemon-reload so the UDP LB binds on rebuild ([#715](https://github.com/dryvist/ansible-proxmox-apps/issues/715)) ([e70d5a6](https://github.com/dryvist/ansible-proxmox-apps/commit/e70d5a6343e8c58cc83a0803724315077bf75db8))

## [1.86.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.85.0...v1.86.0) (2026-07-08)


### Features

* **hermes:** add llm-wiki knowledge base + autonomous GitHub docs-contributor ([#698](https://github.com/dryvist/ansible-proxmox-apps/issues/698)) ([5d78153](https://github.com/dryvist/ansible-proxmox-apps/commit/5d781531152a7b9566481c89b40936f0bcf1e23a))

## [1.85.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.84.1...v1.85.0) (2026-07-08)


### Features

* add AI PR care caller (dep review + release highlights) ([#527](https://github.com/dryvist/ansible-proxmox-apps/issues/527)) ([b40b49f](https://github.com/dryvist/ansible-proxmox-apps/commit/b40b49f509f537ab8c9557105fa65204bf4f09b5))
* add MinIO role for artifact storage ([#158](https://github.com/dryvist/ansible-proxmox-apps/issues/158)) ([15338f2](https://github.com/dryvist/ansible-proxmox-apps/commit/15338f2f1a50d9da00883bc51d02784367854119))
* **ai-ingest:** HAProxy + Cribl Stream fan-in for AI/LLM log sources ([#687](https://github.com/dryvist/ansible-proxmox-apps/issues/687)) ([23ac78d](https://github.com/dryvist/ansible-proxmox-apps/commit/23ac78d71fc18ef79f8144674aa53f7af9de3cba))
* **ai:** AI orchestration roles (Dify/LangFlow/CrewAI) + Langfuse ([#509](https://github.com/dryvist/ansible-proxmox-apps/issues/509)) ([470f839](https://github.com/dryvist/ansible-proxmox-apps/commit/470f8396baf86673ed61f04a011ebf7080172e45))
* **ai:** n8n + LangGraph roles for the AI orchestration tier ([#660](https://github.com/dryvist/ansible-proxmox-apps/issues/660)) ([6ad0e3d](https://github.com/dryvist/ansible-proxmox-apps/commit/6ad0e3dc974ff154195d0e4bb6fbc4930e2e3813))
* **blackbox_exporter:** add WAN active-probe exporter role ([#430](https://github.com/dryvist/ansible-proxmox-apps/issues/430)) ([46cc2f7](https://github.com/dryvist/ansible-proxmox-apps/commit/46cc2f7d3c6a2955a9745d143dd7841e22b3a790))
* **ci:** re-validate inventory data contract on upstream release ([#487](https://github.com/dryvist/ansible-proxmox-apps/issues/487)) ([e7bed6e](https://github.com/dryvist/ansible-proxmox-apps/commit/e7bed6e804616a4b71912e08865dc68b2315fbac))
* **configarr:** enforce TRaSH quality profiles/custom formats via Configarr ([#447](https://github.com/dryvist/ansible-proxmox-apps/issues/447)) ([a5c5260](https://github.com/dryvist/ansible-proxmox-apps/commit/a5c5260c72e7b28766c45455130295c95aa1429e))
* **cribl_edge:** OTLP source + Langfuse destination for LLM fabric traces ([#581](https://github.com/dryvist/ansible-proxmox-apps/issues/581)) ([851e8bf](https://github.com/dryvist/ansible-proxmox-apps/commit/851e8bf2e53d60e1e2e6d7ad1780c8cb3806d5ab))
* **cribl_packs:** deploy orphan Cribl packs and add E2E schedule ([#228](https://github.com/dryvist/ansible-proxmox-apps/issues/228)) ([dc2be6c](https://github.com/dryvist/ansible-proxmox-apps/commit/dc2be6cab5337a7afb08ecde03e28e4898fa2ec6))
* **cribl-edge:** split UniFi firewall/IPS traffic out of the unifi index ([#688](https://github.com/dryvist/ansible-proxmox-apps/issues/688)) ([ec2ad9a](https://github.com/dryvist/ansible-proxmox-apps/commit/ec2ad9a6a07071e2aaa659a93af8e5c9d4b7f4d6))
* **cribl:** per-index HEC outputs (one index = one token) ([#465](https://github.com/dryvist/ansible-proxmox-apps/issues/465)) ([719dea0](https://github.com/dryvist/ansible-proxmox-apps/commit/719dea02f0621a317357293c1b4ac216ae144fe0))
* **cribl:** route UniFi IPFIX/NetFlow to the netflow index ([#415](https://github.com/dryvist/ansible-proxmox-apps/issues/415)) ([b50f5e9](https://github.com/dryvist/ansible-proxmox-apps/commit/b50f5e9cce5253cb511ed9f3fae372aeac253268))
* **cribl:** S2S path — HAProxy :10300 frontend + Stream cribl_tcp input ([#393](https://github.com/dryvist/ansible-proxmox-apps/issues/393)) ([2607e2e](https://github.com/dryvist/ansible-proxmox-apps/commit/2607e2e0b9984360ea5b9c39df019994bb7eec0f))
* **cspell:** migrate to shared org-wide dictionary hierarchy ([08c71ea](https://github.com/dryvist/ansible-proxmox-apps/commit/08c71eaf8a445228b5a6bcc0f07f776cffabfd5e))
* **dns:** export Technitium query logs to the dns syslog family ([#689](https://github.com/dryvist/ansible-proxmox-apps/issues/689)) ([9372bcf](https://github.com/dryvist/ansible-proxmox-apps/commit/9372bcff212db392c6fdfabeae9e13234e3faa92))
* **dns:** llm-large CNAME to the Studio gate host ([#573](https://github.com/dryvist/ansible-proxmox-apps/issues/573)) ([956a381](https://github.com/dryvist/ansible-proxmox-apps/commit/956a381fab37da736b0f3b094ee3922e9c160da9))
* **download_vpn:** API-driven bandwidth QoS + fail-closed LAN-reply routing ([#356](https://github.com/dryvist/ansible-proxmox-apps/issues/356)) ([3eabbc0](https://github.com/dryvist/ansible-proxmox-apps/commit/3eabbc00c043a12c36c3cbb2946b49a81e421a64))
* **download_vpn:** policy-route LAN web-UI replies for cross-subnet access ([#350](https://github.com/dryvist/ansible-proxmox-apps/issues/350)) ([4413289](https://github.com/dryvist/ansible-proxmox-apps/commit/4413289169daa0e39ac3dde79843838b3b14d47e))
* **download_vpn:** seed-then-clean qBittorrent policy (ratio 10 / 45d / 14d inactive) ([#510](https://github.com/dryvist/ansible-proxmox-apps/issues/510)) ([dcb6e37](https://github.com/dryvist/ansible-proxmox-apps/commit/dcb6e371a8476de101811b191b5970a84571ad48))
* **download_vpn:** skip qBittorrent WebUI auth for trusted subnets ([#352](https://github.com/dryvist/ansible-proxmox-apps/issues/352)) ([70b50d9](https://github.com/dryvist/ansible-proxmox-apps/commit/70b50d9ef98a68199ac15ce41358cd153bb10826))
* **download_vpn:** unprivileged-LXC qBittorrent config via runuser + gated restart ([#501](https://github.com/dryvist/ansible-proxmox-apps/issues/501)) ([cbad3d6](https://github.com/dryvist/ansible-proxmox-apps/commit/cbad3d69a406cfffd6c25e579e9be21998b3ecda))
* **download_vpn:** VPN-locked qBittorrent+Prowlarr LXC with fail-closed killswitch ([#286](https://github.com/dryvist/ansible-proxmox-apps/issues/286)) ([58cc4f3](https://github.com/dryvist/ansible-proxmox-apps/commit/58cc4f30d14cc0221621390cd37826abea1fafbe))
* **dr:** keepalived ingress VIP + OpenBao client failover ([#640](https://github.com/dryvist/ansible-proxmox-apps/issues/640)) ([7427386](https://github.com/dryvist/ansible-proxmox-apps/commit/74273865f37ebd38364cd329a7c0a4565d5e57e3))
* **e2e:** add macOS Cribl Edge -&gt; Splunk freshness gate ([80926fb](https://github.com/dryvist/ansible-proxmox-apps/commit/80926fb2bed16c89a90e93cfaac628d1d7c2cf3a))
* **github-runner:** add dryvist/tofu-github runner for Terrakube CI ([#529](https://github.com/dryvist/ansible-proxmox-apps/issues/529)) ([5ceeed1](https://github.com/dryvist/ansible-proxmox-apps/commit/5ceeed1f7a1e5a1a4eed2880934e6c5d1820807c))
* **haproxy:** add opt-in HTTP/HTTPS reverse proxy frontends ([1cbd09b](https://github.com/dryvist/ansible-proxmox-apps/commit/1cbd09b7b83b3646ad5e0a7c997f891dbd651de7))
* **haproxy:** dedicated Nginx UDP relay for macOS syslog (521 -&gt; Edge 1521) ([#692](https://github.com/dryvist/ansible-proxmox-apps/issues/692)) ([68d8142](https://github.com/dryvist/ansible-proxmox-apps/commit/68d81427b8665a76dd98535c7ab4553bb23b4d56))
* **healthchecks:** self-hosted deadman receiver LXC role ([#275](https://github.com/dryvist/ansible-proxmox-apps/issues/275)) ([f506b03](https://github.com/dryvist/ansible-proxmox-apps/commit/f506b0334bd87d0750a2416164c7e9ad1a08078a))
* **hermes_agent:** repoint brain to Qwen3-Coder-30B-A3B on Mac Studio ([#634](https://github.com/dryvist/ansible-proxmox-apps/issues/634)) ([52be4fa](https://github.com/dryvist/ansible-proxmox-apps/commit/52be4fa2867bec4e57cb31a9096d005b5844fd09))
* **hermes_agent:** seed daily Slack status cron ([fd4a36d](https://github.com/dryvist/ansible-proxmox-apps/commit/fd4a36df48575b42a6984c9e123a166949426f1b))
* **hermes_agent:** wire Slack gateway (Socket Mode) ([#641](https://github.com/dryvist/ansible-proxmox-apps/issues/641)) ([3b5916c](https://github.com/dryvist/ansible-proxmox-apps/commit/3b5916c5d43f78a743e7d05a7a320c690eccf508))
* **hermes-agent:** deploy the NousResearch autonomous agent (headless LXC role) ([#492](https://github.com/dryvist/ansible-proxmox-apps/issues/492)) ([4797065](https://github.com/dryvist/ansible-proxmox-apps/commit/4797065fa95d190eb630422853e4d32189151646))
* **hermes:** raise the output-token envelope to the serving cap (32768) ([#683](https://github.com/dryvist/ansible-proxmox-apps/issues/683)) ([b579ae9](https://github.com/dryvist/ansible-proxmox-apps/commit/b579ae9053ab4546b5750e0344bc4750009560a6))
* **homeassistant,phpipam:** add Docker-in-LXC roles ([#475](https://github.com/dryvist/ansible-proxmox-apps/issues/475)) ([6692b1b](https://github.com/dryvist/ansible-proxmox-apps/commit/6692b1b85bbb37e3bc1d4f62f8b44ffe3e1f4faf))
* **idrac_kvm_docker:** add HTML5 iDRAC KVM role with ipmitool fallback ([#256](https://github.com/dryvist/ansible-proxmox-apps/issues/256)) ([ecf2390](https://github.com/dryvist/ansible-proxmox-apps/commit/ecf23908492378c2a323dc81919fce7554a988bd))
* **idrac_kvm_docker:** rebuild viewer image with AVCT client; LXC wiring + ports 5410/5710 ([#284](https://github.com/dryvist/ansible-proxmox-apps/issues/284)) ([e528aa5](https://github.com/dryvist/ansible-proxmox-apps/commit/e528aa56a1e5537faa55d3b03481ac50351691fd))
* **immich:** self-hosted photo/video backup (Docker-in-LXC) ([#344](https://github.com/dryvist/ansible-proxmox-apps/issues/344)) ([9ea5216](https://github.com/dryvist/ansible-proxmox-apps/commit/9ea5216e31ebb9887d211bf04ecfcaedc1b59db8))
* **infisical:** add infisical_docker role + group_vars + tests ([#277](https://github.com/dryvist/ansible-proxmox-apps/issues/277)) ([a87e579](https://github.com/dryvist/ansible-proxmox-apps/commit/a87e579145d6273782ec5787ea3728bd9c8c134f))
* **inventory:** accept DHCP-first container fields (mac, reserved_ip, FQDN ip) ([#399](https://github.com/dryvist/ansible-proxmox-apps/issues/399)) ([1b0ef9f](https://github.com/dryvist/ansible-proxmox-apps/commit/1b0ef9f06c48421fe70d56e101441ddbeac893f7))
* **inventory:** derive each LXC ansible_host from its node, drop global PROXMOX_VE_HOSTNAME ([#443](https://github.com/dryvist/ansible-proxmox-apps/issues/443)) ([107ee3b](https://github.com/dryvist/ansible-proxmox-apps/commit/107ee3bca68b0de9e36e9ffa125a0e08c85af9b3))
* **inventory:** resolve inventory S3-first via amazon.aws (drop sync script) ([#397](https://github.com/dryvist/ansible-proxmox-apps/issues/397)) ([6e2688f](https://github.com/dryvist/ansible-proxmox-apps/commit/6e2688fa1e1c6e3b8b1186de946aaa188267b2f4))
* **langflow:** source secrets from OpenBao, not Doppler ([#613](https://github.com/dryvist/ansible-proxmox-apps/issues/613)) ([563d14a](https://github.com/dryvist/ansible-proxmox-apps/commit/563d14a3d98a0f6e3b258a57860db17d95688da5))
* **langfuse_docker:** provision local LLM provider ([#663](https://github.com/dryvist/ansible-proxmox-apps/issues/663)) ([0904a33](https://github.com/dryvist/ansible-proxmox-apps/commit/0904a33f62ecbec4e800e6454d871b93d5feacba))
* **langfuse:** headless first-run provisioning via LANGFUSE_INIT_* ([#578](https://github.com/dryvist/ansible-proxmox-apps/issues/578)) ([0672c03](https://github.com/dryvist/ansible-proxmox-apps/commit/0672c03954c584655ee028448533e23f5a490da7))
* **langfuse:** source secrets from OpenBao, not Doppler ([#611](https://github.com/dryvist/ansible-proxmox-apps/issues/611)) ([5e94cc0](https://github.com/dryvist/ansible-proxmox-apps/commit/5e94cc0e3fab1bc7e6b3fe0452b2b255c53d3c53))
* **llm_router,llama_cpp:** expose Qwen 3.6 models and map Claude Code aliases ([#624](https://github.com/dryvist/ansible-proxmox-apps/issues/624)) ([33afac8](https://github.com/dryvist/ansible-proxmox-apps/commit/33afac884bcac86ab20b6d2292bede50b77ff52c))
* **llm:** llama.cpp light tier + LiteLLM router; repoint consumers ([#530](https://github.com/dryvist/ansible-proxmox-apps/issues/530)) ([216d2b9](https://github.com/dryvist/ansible-proxmox-apps/commit/216d2b9d7af693a961d36bd9496b9df26418e18a))
* **llm:** route llama-swap + litellm logs to the homelab_llm AI listener ([#691](https://github.com/dryvist/ansible-proxmox-apps/issues/691)) ([aa1504f](https://github.com/dryvist/ansible-proxmox-apps/commit/aa1504f952fb1257132f0f96037bb1b29e85b14b))
* local Hermes LLM — ollama + open_webui roles ([7c90dc3](https://github.com/dryvist/ansible-proxmox-apps/commit/7c90dc3c4ac06dfb1026b9cd04d3c50ed22198e0))
* **media:** add deterministic servarr API keys to SOPS for self-wiring ([#290](https://github.com/dryvist/ansible-proxmox-apps/issues/290)) ([963eced](https://github.com/dryvist/ansible-proxmox-apps/commit/963eced4a0e037045dde30a16d442fdc08c11344))
* **media:** add sortarr role for the Sortarr insights dashboard ([e53ecc1](https://github.com/dryvist/ansible-proxmox-apps/commit/e53ecc11041440506f8585a38f384aede93c7785))
* **media:** add validate-media playbook for indexer health and sync ([#311](https://github.com/dryvist/ansible-proxmox-apps/issues/311)) ([7b1809e](https://github.com/dryvist/ansible-proxmox-apps/commit/7b1809e7e0cd2e405e75f37a916d47bceb060639))
* **media:** bake torrent etiquette defaults — ratio/seed/anon-off/removeCompleted ([#327](https://github.com/dryvist/ansible-proxmox-apps/issues/327)) ([edd63f5](https://github.com/dryvist/ansible-proxmox-apps/commit/edd63f5a66aea2c7f1e7883a0904f297fa0fb77b))
* **media:** cut media stack over to unified /data hardlink layout + resilience ([#400](https://github.com/dryvist/ansible-proxmox-apps/issues/400)) ([4f4cf3b](https://github.com/dryvist/ansible-proxmox-apps/commit/4f4cf3bb1d005dedc31c3db53e6509fb7ff4598c))
* **media:** jellyseerr role + idempotent Servarr-API self-wiring ([#289](https://github.com/dryvist/ansible-proxmox-apps/issues/289)) ([af2b707](https://github.com/dryvist/ansible-proxmox-apps/commit/af2b7079cda6cd4d618a12360e0b2575f7eb2429))
* **media:** migrate request app from deprecated Jellyseerr to Seerr ([#307](https://github.com/dryvist/ansible-proxmox-apps/issues/307)) ([4e03af1](https://github.com/dryvist/ansible-proxmox-apps/commit/4e03af1ddd4fdda959927a2fb8ec4209c5f72b41))
* **media:** persist download-queue state on the shared data volume ([6de9808](https://github.com/dryvist/ansible-proxmox-apps/commit/6de9808727ee1151b1ea027ac6a6342a3216c592))
* **media:** split movies and shows into separate ZFS datasets ([#306](https://github.com/dryvist/ansible-proxmox-apps/issues/306)) ([8601008](https://github.com/dryvist/ansible-proxmox-apps/commit/86010086a37e079cd2e83504e939eba4e8eafc1b))
* **media:** sticky failover to a backup VPN tunnel endpoint ([43fd7f0](https://github.com/dryvist/ansible-proxmox-apps/commit/43fd7f0188be7229f5166e526c19ea2836c56765))
* **media:** unattended security upgrades on the downloader + wiring-contract tests ([#708](https://github.com/dryvist/ansible-proxmox-apps/issues/708)) ([5536896](https://github.com/dryvist/ansible-proxmox-apps/commit/5536896c43ed14f2380759a281762ad6ab4ff908))
* **minio:** add validation checks and 10-year noncurrent lifecycle policy ([#163](https://github.com/dryvist/ansible-proxmox-apps/issues/163)) ([a1106c2](https://github.com/dryvist/ansible-proxmox-apps/commit/a1106c2249037351f6d79107b76fed8afd974234))
* **minio:** mirror infra artifacts into local bucket for offline hosts ([#171](https://github.com/dryvist/ansible-proxmox-apps/issues/171)) ([47bfbfe](https://github.com/dryvist/ansible-proxmox-apps/commit/47bfbfe384f805fdff0ee2e03b0565a4be3170f9))
* **monitoring:** network_quality role (smokeping_prober) on the prometheus LXC ([#456](https://github.com/dryvist/ansible-proxmox-apps/issues/456)) ([036e9f2](https://github.com/dryvist/ansible-proxmox-apps/commit/036e9f21548e9409afd504c3dcc17bee7b2e3761))
* **netmon:** per-WAN Telegraf collection into the Splunk netmon index ([#383](https://github.com/dryvist/ansible-proxmox-apps/issues/383)) ([d4ec0f6](https://github.com/dryvist/ansible-proxmox-apps/commit/d4ec0f61a339f755088ab59831ade370c3815f51))
* **ntp:** vendor ntp role and add client baseline ([#253](https://github.com/dryvist/ansible-proxmox-apps/issues/253)) ([27264e4](https://github.com/dryvist/ansible-proxmox-apps/commit/27264e4a742218bd5aabc4daf78316fe6dc09437)), closes [#243](https://github.com/dryvist/ansible-proxmox-apps/issues/243)
* **object-storage:** add artifacts + idrac buckets, repoint technitium off minio ([#497](https://github.com/dryvist/ansible-proxmox-apps/issues/497)) ([e213cf0](https://github.com/dryvist/ansible-proxmox-apps/commit/e213cf04edff131a59dfd26a588451e1b3b4ad64))
* **object-storage:** add RustFS object_storage role replacing MinIO ([#455](https://github.com/dryvist/ansible-proxmox-apps/issues/455)) ([0831def](https://github.com/dryvist/ansible-proxmox-apps/commit/0831def422287dc6ec84206b6084ac465135b210))
* **openbao:** 3-node Raft HA + on-prem static-key unseal + AI RBAC ([#500](https://github.com/dryvist/ansible-proxmox-apps/issues/500)) ([e03bcfe](https://github.com/dryvist/ansible-proxmox-apps/commit/e03bcfe8a77f8494151224c334e1870ee9259fae))
* **openbao:** add OpenBao secrets-manager role (Raft node 1) ([f92ab0a](https://github.com/dryvist/ansible-proxmox-apps/commit/f92ab0a29272d548e517ae64d570682570ba8d54))
* **openbao:** add openbao_secrets role, migrate AI secrets bao-first ([#533](https://github.com/dryvist/ansible-proxmox-apps/issues/533)) ([8421a3d](https://github.com/dryvist/ansible-proxmox-apps/commit/8421a3d470873676e5b49d3af5d5c515b6518aa7))
* **openbao:** automated raft snapshot timer + seal/liveness alerting ([#553](https://github.com/dryvist/ansible-proxmox-apps/issues/553)) ([493eeb0](https://github.com/dryvist/ansible-proxmox-apps/commit/493eeb0150998fbf948f3706b9ac7d1027a0b363))
* **openbao:** enable the file audit device and ship it to openbao_audit ([#693](https://github.com/dryvist/ansible-proxmox-apps/issues/693)) ([1c9a8a2](https://github.com/dryvist/ansible-proxmox-apps/commit/1c9a8a233f4180d363628946359c049c58c6657e))
* **openbao:** generalize openbao_secrets to per-domain fetch ([#542](https://github.com/dryvist/ansible-proxmox-apps/issues/542)) ([200d767](https://github.com/dryvist/ansible-proxmox-apps/commit/200d76732cbf67f3131566887a94551481fa6509))
* **openbao:** split RBAC by resource domain, fix live-cluster provisioning ([#540](https://github.com/dryvist/ansible-proxmox-apps/issues/540)) ([49b9069](https://github.com/dryvist/ansible-proxmox-apps/commit/49b90693479d1aa928641dd3e18f2602b8531348))
* **openproject:** add OpenProject CE Docker-in-LXC role ([#244](https://github.com/dryvist/ansible-proxmox-apps/issues/244)) ([b370e76](https://github.com/dryvist/ansible-proxmox-apps/commit/b370e765ab7f47732d38a1ef338ad208e8326238))
* **pipeline:** consume syslog_port_map as single source of truth + FQDN Splunk host ([#390](https://github.com/dryvist/ansible-proxmox-apps/issues/390)) ([ec835af](https://github.com/dryvist/ansible-proxmox-apps/commit/ec835af6e7f73a54e3bccc97996c37959acb1be7))
* **plex:** self-claim by minting a claim token from PLEX_TOKEN ([#441](https://github.com/dryvist/ansible-proxmox-apps/issues/441)) ([6bbd392](https://github.com/dryvist/ansible-proxmox-apps/commit/6bbd3925888e0e540a84a0d8d80bc6af0879aff8))
* **plex:** switch to Plex v2 apt repo (ed25519) for Debian 13 ([#297](https://github.com/dryvist/ansible-proxmox-apps/issues/297)) ([0d0f202](https://github.com/dryvist/ansible-proxmox-apps/commit/0d0f202175ee6a6707918a56134711d00b4617d3))
* **plex:** warn loudly when the config dir is not on a persistent mount ([#461](https://github.com/dryvist/ansible-proxmox-apps/issues/461)) ([a2e8cb6](https://github.com/dryvist/ansible-proxmox-apps/commit/a2e8cb6e355a45f6962a8138b5c55c54321a0a33))
* **prometheus:** remote_write → Cribl Stream → Splunk netmon ([#469](https://github.com/dryvist/ansible-proxmox-apps/issues/469)) ([a7aef9f](https://github.com/dryvist/ansible-proxmox-apps/commit/a7aef9f37add48842e914ca310d7aa45160f0b8e))
* provision Dify local LLM models ([#617](https://github.com/dryvist/ansible-proxmox-apps/issues/617)) ([678d350](https://github.com/dryvist/ansible-proxmox-apps/commit/678d3502e1fc9c3659f1af4cd69eb496b6fb8ace))
* **service_deadman:** deadman watchdog for keystone SPOFs ([8815426](https://github.com/dryvist/ansible-proxmox-apps/commit/88154268f5893bdc5cbf1f7d94ccc44fce797b6d))
* **syslog_forwarder:** forward infra LXC logs to the Cribl pipeline ([#377](https://github.com/dryvist/ansible-proxmox-apps/issues/377)) ([5ba4e7c](https://github.com/dryvist/ansible-proxmox-apps/commit/5ba4e7c97750db63c4356b0cf08b5ce9d4097056))
* **syslog:** per-program rsyslog routes + proxy family sourcetype split ([#690](https://github.com/dryvist/ansible-proxmox-apps/issues/690)) ([80b2538](https://github.com/dryvist/ansible-proxmox-apps/commit/80b2538fdf61ed12e5aefe094b85dc89e6e9339f))
* **technitium_dns:** native primary/secondary HA mode ([#319](https://github.com/dryvist/ansible-proxmox-apps/issues/319)) ([d38bd65](https://github.com/dryvist/ansible-proxmox-apps/commit/d38bd651035f7f44a683edc8c86761bce96beb26))
* **technitium_dns:** prune retired guest A records ([#535](https://github.com/dryvist/ansible-proxmox-apps/issues/535)) ([a281c92](https://github.com/dryvist/ansible-proxmox-apps/commit/a281c927c4327d0be256409ac4c5555663baf92f))
* **technitium:** install bare-metal from our MinIO mirror, drop the dead vendor host ([a1e48a9](https://github.com/dryvist/ansible-proxmox-apps/commit/a1e48a9a2d097fde10242b3ba1b29a7bf5f0753c))
* **telemetry:** instrument hermes_agent + open_webui via Cribl OTLP ([#665](https://github.com/dryvist/ansible-proxmox-apps/issues/665)) ([353cf77](https://github.com/dryvist/ansible-proxmox-apps/commit/353cf77849a21244fe6cfd1139407da63690b3e9))
* **traefik+technitium:** front Proxmox cluster UI at the subdomain apex ([#376](https://github.com/dryvist/ansible-proxmox-apps/issues/376)) ([ee2d23b](https://github.com/dryvist/ansible-proxmox-apps/commit/ee2d23b95cef7117857612ea6f03787ca0e6fe33))
* **traefik:** HTTPS ingress for all service UIs via wildcard ACME ([58064c9](https://github.com/dryvist/ansible-proxmox-apps/commit/58064c9db1dba2cd4915fc42b6d09ef50e344182)), closes [#247](https://github.com/dryvist/ansible-proxmox-apps/issues/247)
* **traefik:** support HTTPS backends with self-signed certs ([#337](https://github.com/dryvist/ansible-proxmox-apps/issues/337)) ([57fa095](https://github.com/dryvist/ansible-proxmox-apps/commit/57fa095937e26fe17f30682ae321b0cf2176f3c5))
* **ui:** headless admin provisioning for Open WebUI and Dify + dify data-dir ownership fixes ([#591](https://github.com/dryvist/ansible-proxmox-apps/issues/591)) ([13eab19](https://github.com/dryvist/ansible-proxmox-apps/commit/13eab1906e453a1f2775cd08aaeb51d734238347))
* **unifi_metrics:** ship full UniFi controller telemetry to Splunk ([#425](https://github.com/dryvist/ansible-proxmox-apps/issues/425)) ([a180746](https://github.com/dryvist/ansible-proxmox-apps/commit/a1807469aef07f497752ebc3501a0377e5980369))
* **wan_hop_discovery:** echo-validated dynamic ISP-hop discovery ([#463](https://github.com/dryvist/ansible-proxmox-apps/issues/463)) ([9968909](https://github.com/dryvist/ansible-proxmox-apps/commit/9968909db63526c565e091372d25012479d3b97f))
* **zot_registry:** self-hosted Zot registry + docker mirror client config ([#287](https://github.com/dryvist/ansible-proxmox-apps/issues/287)) ([dffd5a5](https://github.com/dryvist/ansible-proxmox-apps/commit/dffd5a5097e9e75a3d4e58738cfa4745415e32c8))


### Bug Fixes

* add automation bots to AI Moderator skip-bots ([#208](https://github.com/dryvist/ansible-proxmox-apps/issues/208)) ([802af38](https://github.com/dryvist/ansible-proxmox-apps/commit/802af38c30c775fc9678e002572a3caae7aa83bb))
* **agent_exec:** correct LangChain instrumentor import casing ([6becd87](https://github.com/dryvist/ansible-proxmox-apps/commit/6becd8729609f25db7669c705a078f2e326d93a5))
* **ai:** correct Hermes brain docs and OpenBao ai/llm KV path ([#696](https://github.com/dryvist/ansible-proxmox-apps/issues/696)) ([a059664](https://github.com/dryvist/ansible-proxmox-apps/commit/a059664d790e56642b72bf45d2b68ff7a3259ad3))
* **apt_cacher_ng:** append :443$ to PassThroughPattern for CONNECT match ([#176](https://github.com/dryvist/ansible-proxmox-apps/issues/176)) ([b4c0b69](https://github.com/dryvist/ansible-proxmox-apps/commit/b4c0b693b3eadeb735c62719511290bfa503a0cd))
* **apt_cacher_ng:** passthrough packages.microsoft.com HTTPS CONNECT ([#648](https://github.com/dryvist/ansible-proxmox-apps/issues/648)) ([f7d7f77](https://github.com/dryvist/ansible-proxmox-apps/commit/f7d7f77d99791bc85a404a69c2d6b5de505c96e5))
* apt-cacher-ng startup + minio restricted-outbound deployment ([#161](https://github.com/dryvist/ansible-proxmox-apps/issues/161)) ([60d6811](https://github.com/dryvist/ansible-proxmox-apps/commit/60d6811029a8014f4d5d415b18217bc64207ee96))
* **ci:** accept apex ingress entries in schema + wrap long test lines ([#385](https://github.com/dryvist/ansible-proxmox-apps/issues/385)) ([9e7bb38](https://github.com/dryvist/ansible-proxmox-apps/commit/9e7bb3896190675d87a82d4200f72256e36965a1))
* **ci:** add gh-aw-pin-refresh workflow and recompile lock files ([3a77fdf](https://github.com/dryvist/ansible-proxmox-apps/commit/3a77fdf5a5e6ab7800e5b5e4da7a5511084adedf))
* **ci:** add YAML document start to ai-pr-care workflow ([#531](https://github.com/dryvist/ansible-proxmox-apps/issues/531)) ([7d2c366](https://github.com/dryvist/ansible-proxmox-apps/commit/7d2c366a46c8ebe13f45a09c29fa3b08465a1fc0))
* **ci:** add YAML document-start to two issue-automation workflows ([#564](https://github.com/dryvist/ansible-proxmox-apps/issues/564)) ([de2d4f4](https://github.com/dryvist/ansible-proxmox-apps/commit/de2d4f4592d95b733b18df9a7733d101e0b36f11))
* **ci:** remove deprecated app-id secret passthrough ([8b22c0a](https://github.com/dryvist/ansible-proxmox-apps/commit/8b22c0a194fc1497d865006ef5a2932404a9b078))
* **ci:** repoint release-please caller to org-native reusable workflow ([#292](https://github.com/dryvist/ansible-proxmox-apps/issues/292)) ([aecf5e4](https://github.com/dryvist/ansible-proxmox-apps/commit/aecf5e4581b04be40f85ec129602b7bae1aed30a))
* correct stale reusable refs, normalize resolver, add backlog sweep ([#554](https://github.com/dryvist/ansible-proxmox-apps/issues/554)) ([25c062d](https://github.com/dryvist/ansible-proxmox-apps/commit/25c062d610bc6fe48576ff78b1115c5ae3c10591))
* **cribl_edge:** correct inputs.yml key format to plain ID ([d4fbfba](https://github.com/dryvist/ansible-proxmox-apps/commit/d4fbfbab89a41bcf571766d569794547dbb26b28))
* **cribl_edge:** correct systemd service name cribl → cribl-edge ([#175](https://github.com/dryvist/ansible-proxmox-apps/issues/175)) ([77917ac](https://github.com/dryvist/ansible-proxmox-apps/commit/77917acdb037877357bc9c333a1a86a66791a009))
* **cribl_edge:** deploy all config to local/edge instead of local/cribl ([#191](https://github.com/dryvist/ansible-proxmox-apps/issues/191)) ([cb0fdc4](https://github.com/dryvist/ansible-proxmox-apps/commit/cb0fdc4806e3f5af438e06c24eb2938f5fa2317b))
* **cribl_stream:** add required prometheusAPI field to prometheus_rw input ([#476](https://github.com/dryvist/ansible-proxmox-apps/issues/476)) ([2826463](https://github.com/dryvist/ansible-proxmox-apps/commit/2826463ad0f2370d4186ce51811e1baf4123bc6a))
* **cribl_stream:** conditionally stamp Splunk metadata on the S2S input ([#417](https://github.com/dryvist/ansible-proxmox-apps/issues/417)) ([795d983](https://github.com/dryvist/ansible-proxmox-apps/commit/795d983614325048b3ef17ac0f34ffdc31c078d0))
* **cribl_stream:** S2S input must be tcpjson — cribl_tcp is distributed-only ([#408](https://github.com/dryvist/ansible-proxmox-apps/issues/408)) ([3443160](https://github.com/dryvist/ansible-proxmox-apps/commit/34431602589a8d9ddf3002bc89ab97090eceb917))
* **cribl-edge:** finalize the unifi_fw split regex from live gateway samples ([#709](https://github.com/dryvist/ansible-proxmox-apps/issues/709)) ([510c759](https://github.com/dryvist/ansible-proxmox-apps/commit/510c75933f515ecfb45874f7d89986d64a50d72b))
* **cribl:** coerce non-finite netmon metric values; rename index to netmon_metrics ([#485](https://github.com/dryvist/ansible-proxmox-apps/issues/485)) ([a8a8db4](https://github.com/dryvist/ansible-proxmox-apps/commit/a8a8db4cc7504061bd4612bd548ca3483ef2ef8e))
* **cribl:** idempotent converge — guard mode-edge, drift-check stream outputs ([#402](https://github.com/dryvist/ansible-proxmox-apps/issues/402)) ([91df14f](https://github.com/dryvist/ansible-proxmox-apps/commit/91df14fe32238d42548a255ce84ec0974d84efce))
* **cribl:** install sudo so become_user: cribl actually works ([#173](https://github.com/dryvist/ansible-proxmox-apps/issues/173)) ([eb63022](https://github.com/dryvist/ansible-proxmox-apps/commit/eb630223b33ab053dcf476f6c3bb96e26236f586))
* **cribl:** send Splunk HEC through the dedicated splunk-hec ingress ([#595](https://github.com/dryvist/ansible-proxmox-apps/issues/595)) ([821d723](https://github.com/dryvist/ansible-proxmox-apps/commit/821d723bc7c0ef73756fb9d484e80b08a65a0e41))
* **cribl:** serve tarball from object-storage (RustFS), not minio ([#496](https://github.com/dryvist/ansible-proxmox-apps/issues/496)) ([b560a5c](https://github.com/dryvist/ansible-proxmox-apps/commit/b560a5c3af423faa3a7b7464c22831d07bfa144b))
* **deps:** refresh gh-aw action SHA pins ([319b1e4](https://github.com/dryvist/ansible-proxmox-apps/commit/319b1e493d4a47dd85e42b2a2fdc3a3f22f69f34))
* **deps:** refresh gh-aw action SHA pins ([a8d4b79](https://github.com/dryvist/ansible-proxmox-apps/commit/a8d4b79080495d4e880aa410777da85e1aa2801b))
* **deps:** refresh gh-aw action SHA pins ([#218](https://github.com/dryvist/ansible-proxmox-apps/issues/218)) ([4f2a598](https://github.com/dryvist/ansible-proxmox-apps/commit/4f2a5986fc134fbf6e173ba93da67c12c1b9b931))
* **deps:** refresh gh-aw action SHA pins ([#226](https://github.com/dryvist/ansible-proxmox-apps/issues/226)) ([6c27210](https://github.com/dryvist/ansible-proxmox-apps/commit/6c2721066f0977babd758ddfb97ed58e22f965c8))
* **deps:** refresh gh-aw action SHA pins ([#229](https://github.com/dryvist/ansible-proxmox-apps/issues/229)) ([9f2c8f9](https://github.com/dryvist/ansible-proxmox-apps/commit/9f2c8f980a99c25d075689490e67e6b49edd297c))
* **deps:** refresh gh-aw action SHA pins ([#233](https://github.com/dryvist/ansible-proxmox-apps/issues/233)) ([1e422f7](https://github.com/dryvist/ansible-proxmox-apps/commit/1e422f710e96ea288870ce8826e9890b94c91b28))
* **deps:** refresh gh-aw action SHA pins ([#240](https://github.com/dryvist/ansible-proxmox-apps/issues/240)) ([db96357](https://github.com/dryvist/ansible-proxmox-apps/commit/db96357f6089ccf75089020ff525e565f72c7222))
* **deps:** refresh gh-aw action SHA pins ([#251](https://github.com/dryvist/ansible-proxmox-apps/issues/251)) ([d89e82d](https://github.com/dryvist/ansible-proxmox-apps/commit/d89e82ddb98215aa125bdc59559f202d549bcb16))
* **deps:** refresh gh-aw action SHA pins ([#258](https://github.com/dryvist/ansible-proxmox-apps/issues/258)) ([afbd69d](https://github.com/dryvist/ansible-proxmox-apps/commit/afbd69d59c6456e600a21886a7c77af9b974ada9))
* **deps:** refresh gh-aw action SHA pins ([#262](https://github.com/dryvist/ansible-proxmox-apps/issues/262)) ([e15de38](https://github.com/dryvist/ansible-proxmox-apps/commit/e15de38c006b8bbd1b289a8959fc19e23e51ae22))
* **deps:** refresh gh-aw action SHA pins [aw:gh-aw-pin-refresh] ([#278](https://github.com/dryvist/ansible-proxmox-apps/issues/278)) ([110058d](https://github.com/dryvist/ansible-proxmox-apps/commit/110058d08ce4713db7e5d0e7098e87c0dd70fcd8))
* **dify:** web SSR needs absolute API URLs ([#571](https://github.com/dryvist/ansible-proxmox-apps/issues/571)) ([cfa832e](https://github.com/dryvist/ansible-proxmox-apps/commit/cfa832e64ec054c552307f9e9461f4e394738288))
* **download_vpn:** add openresolv so wg-quick DNS= directive works on Debian 13 LXC ([#293](https://github.com/dryvist/ansible-proxmox-apps/issues/293)) ([f05532b](https://github.com/dryvist/ansible-proxmox-apps/commit/f05532b6b066ec85734b63488580618b44033755))
* **download_vpn:** correct qBittorrent uTP/overhead rate-limit API field names ([#359](https://github.com/dryvist/ansible-proxmox-apps/issues/359)) ([1a56300](https://github.com/dryvist/ansible-proxmox-apps/commit/1a563004d6b34a91b214e5706e45a66702706869))
* **download_vpn:** qBittorrent bandwidth/queue config + service auto-recovery ([#481](https://github.com/dryvist/ansible-proxmox-apps/issues/481)) ([f59c7cd](https://github.com/dryvist/ansible-proxmox-apps/commit/f59c7cd5604cd275ca89e84432cc4cd4fb2fa04d))
* **download_vpn:** re-assert lanroute table before deploy-time gate ([#371](https://github.com/dryvist/ansible-proxmox-apps/issues/371)) ([93d4981](https://github.com/dryvist/ansible-proxmox-apps/commit/93d498154819845ede340e92105247c7cfc40b48)), closes [#367](https://github.com/dryvist/ansible-proxmox-apps/issues/367)
* **download_vpn:** set qBittorrent auth whitelist via API, not template ([#361](https://github.com/dryvist/ansible-proxmox-apps/issues/361)) ([e6122d8](https://github.com/dryvist/ansible-proxmox-apps/commit/e6122d8e8babdb4096bba2f9190eb7b604e717c4)), closes [#355](https://github.com/dryvist/ansible-proxmox-apps/issues/355)
* **download_vpn:** skip apt cache refresh when the proxy is unreachable ([#364](https://github.com/dryvist/ansible-proxmox-apps/issues/364)) ([1909b3e](https://github.com/dryvist/ansible-proxmox-apps/commit/1909b3e50610c3b3a3967f237acc7a1dacfe0100)), closes [#363](https://github.com/dryvist/ansible-proxmox-apps/issues/363)
* **download_vpn:** tighten qBittorrent rate limits, schedule, and seeding ([#354](https://github.com/dryvist/ansible-proxmox-apps/issues/354)) ([4e28939](https://github.com/dryvist/ansible-proxmox-apps/commit/4e289395ef2b04be313b5d920e0dff2a11d1975b))
* **download_vpn:** use wg-quick auto routing — drop recursive Table=off design ([#298](https://github.com/dryvist/ansible-proxmox-apps/issues/298)) ([a069b77](https://github.com/dryvist/ansible-proxmox-apps/commit/a069b778fd4c5f848bec9247596a18ea408293d8))
* **download_vpn:** wait for the LAN gateway before lanroute adds routes ([9975090](https://github.com/dryvist/ansible-proxmox-apps/commit/997509029b787ab62bfeb405201fef0f0b578d48))
* **e2e:** improve Cribl and macOS diagnostics ([#666](https://github.com/dryvist/ansible-proxmox-apps/issues/666)) ([33f0be8](https://github.com/dryvist/ansible-proxmox-apps/commit/33f0be8633e54021d425b1aad182de1e1f133ac0))
* **e2e:** repair validation harness — check mode, Edge paths, per-edge tests, loud gate ([#388](https://github.com/dryvist/ansible-proxmox-apps/issues/388)) ([673d20d](https://github.com/dryvist/ansible-proxmox-apps/commit/673d20dc4b5c09c8b8a2ed6ae9d064b4706b37c7))
* **e2e:** search srcPort (Cribl netflow field name); unshadow inventory_path ([#395](https://github.com/dryvist/ansible-proxmox-apps/issues/395)) ([5150cf9](https://github.com/dryvist/ansible-proxmox-apps/commit/5150cf900a379503bb27a3c891c2f96f308ca89d))
* freeze llm-fast GPU serving + drop its router deployments until the host fault is resolved ([#586](https://github.com/dryvist/ansible-proxmox-apps/issues/586)) ([6177bc5](https://github.com/dryvist/ansible-proxmox-apps/commit/6177bc53779651060d11cc8308c1e3bea9f9fa20))
* **gh-aw:** recompile agentic workflow lock files with v0.68.1 ([d8fcfbd](https://github.com/dryvist/ansible-proxmox-apps/commit/d8fcfbd3fe150b3a5cfaa2d02c63017a4df5bacc))
* **haproxy:** flush pending config reloads before verifying listeners ([#649](https://github.com/dryvist/ansible-proxmox-apps/issues/649)) ([1d077a8](https://github.com/dryvist/ansible-proxmox-apps/commit/1d077a85cf700670d65125607d0a63143e718630))
* **hermes_agent:** use gateway run --replace instead of gateway start ([#632](https://github.com/dryvist/ansible-proxmox-apps/issues/632)) ([56abf5f](https://github.com/dryvist/ansible-proxmox-apps/commit/56abf5f22f2c65852d03ceb6899ee3a5b3e9c1fe))
* **hermes-agent:** cap model.max_tokens to stop context-overflow death loop ([#656](https://github.com/dryvist/ansible-proxmox-apps/issues/656)) ([31d1cdf](https://github.com/dryvist/ansible-proxmox-apps/commit/31d1cdf03a96f395449ce8a70afe6538b24ff26d))
* **idrac:** anon-read bucket + default build URL to RustFS mirror ([#504](https://github.com/dryvist/ansible-proxmox-apps/issues/504)) ([3a4e08f](https://github.com/dryvist/ansible-proxmox-apps/commit/3a4e08f5b38a9a5bc866b9fbe61cd93c08f00b89))
* **infra:** add restart-on-failure backoff to keystone LB services ([#421](https://github.com/dryvist/ansible-proxmox-apps/issues/421)) ([84c613c](https://github.com/dryvist/ansible-proxmox-apps/commit/84c613ca023118b474166261c4a428678e303d66))
* **inventory-contract:** vm_entry ip accepts FQDN like container_entry ([#537](https://github.com/dryvist/ansible-proxmox-apps/issues/537)) ([cd89001](https://github.com/dryvist/ansible-proxmox-apps/commit/cd89001071c7e811d2180a076b2891c9095aa837))
* **inventory-schema:** accept non-apex multi-backend ingress pools ([#560](https://github.com/dryvist/ansible-proxmox-apps/issues/560)) ([a2c4e14](https://github.com/dryvist/ansible-proxmox-apps/commit/a2c4e14a7540c9707a7847775a3e8e83fc4f2ec3))
* **inventory-schema:** make port registries extensible ([#326](https://github.com/dryvist/ansible-proxmox-apps/issues/326)) ([8bf0b39](https://github.com/dryvist/ansible-proxmox-apps/commit/8bf0b39bbd3a7f10d1fc8053f08d94f0f576d189))
* **inventory:** assign unifi_metrics_group from unifi_metrics tag ([#445](https://github.com/dryvist/ansible-proxmox-apps/issues/445)) ([1fe7b7f](https://github.com/dryvist/ansible-proxmox-apps/commit/1fe7b7f842b848d7631b1a197e5a7dc115e6c18e))
* **inventory:** fail loud instead of silently using a stale cache ([#418](https://github.com/dryvist/ansible-proxmox-apps/issues/418)) ([b628045](https://github.com/dryvist/ansible-proxmox-apps/commit/b628045bde6d4de224b15fdcd5550c59b46cd3d2))
* **inventory:** localhost loader discovers a boto3-capable interpreter ([#521](https://github.com/dryvist/ansible-proxmox-apps/issues/521)) ([1e70003](https://github.com/dryvist/ansible-proxmox-apps/commit/1e70003bb2224ac9d003335b12d9e306cdc48b75))
* **inventory:** scope the shared OTEL endpoint to all hosts, not just ai_orchestration_group ([#673](https://github.com/dryvist/ansible-proxmox-apps/issues/673)) ([585def5](https://github.com/dryvist/ansible-proxmox-apps/commit/585def5c254766b511dbc39314ad6d31042f8692))
* **inventory:** scrub manual terragrunt-output instructions from fail messages ([#398](https://github.com/dryvist/ansible-proxmox-apps/issues/398)) ([227dafa](https://github.com/dryvist/ansible-proxmox-apps/commit/227dafae6fc9c707b2b507bac0d6840b63f1a9fa))
* **jellyseerr:** complete owner + service registration automatically ([#304](https://github.com/dryvist/ansible-proxmox-apps/issues/304)) ([ea4aa53](https://github.com/dryvist/ansible-proxmox-apps/commit/ea4aa536daa24dc9c12b4a58fa84852a107bd299))
* **langgraph:** render pyproject.toml with valid TOML comments ([#670](https://github.com/dryvist/ansible-proxmox-apps/issues/670)) ([39fbec8](https://github.com/dryvist/ansible-proxmox-apps/commit/39fbec8a2ad541755e0ad25fe8efc3a736c0d32a))
* **llama_cpp:** escape-proof asset regexes ([#550](https://github.com/dryvist/ansible-proxmox-apps/issues/550)) ([07eca1e](https://github.com/dryvist/ansible-proxmox-apps/commit/07eca1e2bba6f48514ddd3f4a762af37f8d759b1))
* **llama_cpp:** flash-attn flag requires a value in current llama.cpp ([#566](https://github.com/dryvist/ansible-proxmox-apps/issues/566)) ([a95dfef](https://github.com/dryvist/ansible-proxmox-apps/commit/a95dfef76b6fe6f0f8b1349c0d6e102b671a2159))
* **llama_cpp:** install libgomp1 runtime dependency ([#563](https://github.com/dryvist/ansible-proxmox-apps/issues/563)) ([6d33403](https://github.com/dryvist/ansible-proxmox-apps/commit/6d33403f5b8d096b6a7a40823a258b21f2f4b6b4))
* **llama_cpp:** preserve SONAME symlinks; self-healing install gate ([#556](https://github.com/dryvist/ansible-proxmox-apps/issues/556)) ([f21934e](https://github.com/dryvist/ansible-proxmox-apps/commit/f21934e2951d17c8d8a9fb74f01722fe80883fdb))
* **llama_cpp:** remove hermes-4-14b and guardrail against &gt;=14B on llm-fast ([#629](https://github.com/dryvist/ansible-proxmox-apps/issues/629)) ([035defd](https://github.com/dryvist/ansible-proxmox-apps/commit/035defd7fbd950123f09b2e4f541f0284b69ff6a))
* **llama_cpp:** stat-gate GGUF staging so existing models are never re-downloaded ([#593](https://github.com/dryvist/ansible-proxmox-apps/issues/593)) ([35ae8ef](https://github.com/dryvist/ansible-proxmox-apps/commit/35ae8eff7aecab89f52134821cff640ff02a3f8c))
* **llama_cpp:** swap chat models instead of full co-residency; drop no-mmap ([#577](https://github.com/dryvist/ansible-proxmox-apps/issues/577)) ([7522448](https://github.com/dryvist/ansible-proxmox-apps/commit/752244804adc5ce860cf03c93174d91bd24508c9))
* **llama_cpp:** tolerate asset-less latest release; CPU standby host_vars ([#547](https://github.com/dryvist/ansible-proxmox-apps/issues/547)) ([30c635a](https://github.com/dryvist/ansible-proxmox-apps/commit/30c635aaba39a475704bbd1c99bbf128411d30f7))
* **llamaindex:** embeddings via the fabric router, retire local Ollama ([#541](https://github.com/dryvist/ansible-proxmox-apps/issues/541)) ([0223b61](https://github.com/dryvist/ansible-proxmox-apps/commit/0223b611cab83af0f7b7337bffb7f7909fa39410))
* **llm_router,hermes_agent:** advertise Qwen3-Coder context window; fix Hermes alias ([#646](https://github.com/dryvist/ansible-proxmox-apps/issues/646)) ([4271393](https://github.com/dryvist/ansible-proxmox-apps/commit/427139383c2df5ae127df811068e4dc598309a24))
* **llm_router,open_webui:** return 401 not 500 on auth failure; make env API key authoritative ([#614](https://github.com/dryvist/ansible-proxmox-apps/issues/614)) ([d36bd21](https://github.com/dryvist/ansible-proxmox-apps/commit/d36bd216ab52761d8b8c9670c3bc30e0908aa72a))
* **llm_router:** dial the llm-large gate at its apex-level alias ([#603](https://github.com/dryvist/ansible-proxmox-apps/issues/603)) ([ae2811a](https://github.com/dryvist/ansible-proxmox-apps/commit/ae2811aa53e24b5e9c15b028a3957d0cd38b2e99))
* **llm_router:** drop aliases whose backends are no longer served ([#699](https://github.com/dryvist/ansible-proxmox-apps/issues/699)) ([c23936a](https://github.com/dryvist/ansible-proxmox-apps/commit/c23936a21ef2d6980f6b1411ab06995604742492))
* **llm_router:** map large-tier aliases to the gate's real model ids ([#606](https://github.com/dryvist/ansible-proxmox-apps/issues/606)) ([c09bb88](https://github.com/dryvist/ansible-proxmox-apps/commit/c09bb8857534e96f32ca393bc09bf5e3ab09555c))
* **llm_router:** passive health recovery by default ([#583](https://github.com/dryvist/ansible-proxmox-apps/issues/583)) ([701b884](https://github.com/dryvist/ansible-proxmox-apps/commit/701b884362942c60a32ec9a6bd607a404f0983af))
* **llm_router:** propagate model context windows ([#664](https://github.com/dryvist/ansible-proxmox-apps/issues/664)) ([547e2cd](https://github.com/dryvist/ansible-proxmox-apps/commit/547e2cd5b67545729bf1297253ca24f98459689d))
* **llm:** stop Hermes brain 400s and router 500s ([#658](https://github.com/dryvist/ansible-proxmox-apps/issues/658)) ([224434e](https://github.com/dryvist/ansible-proxmox-apps/commit/224434ee62f235f951f1082cc47e96597d8d4881))
* **media:** reconcile Seerr Sonarr/Radarr root folder on drift ([#310](https://github.com/dryvist/ansible-proxmox-apps/issues/310)) ([3cc3b59](https://github.com/dryvist/ansible-proxmox-apps/commit/3cc3b59e2d5a181bb37e18e6c9504fdceae919fa))
* **media:** run VPN downloader last so it can't block the stack ([7ba5f0b](https://github.com/dryvist/ansible-proxmox-apps/commit/7ba5f0b209788e50d97b693370230a4047456fcd))
* **media:** self-healing Jellyseerr wiring + idempotent non-fatal Plex claim ([#301](https://github.com/dryvist/ansible-proxmox-apps/issues/301)) ([120bae7](https://github.com/dryvist/ansible-proxmox-apps/commit/120bae74641c94492701f03409af2ec7ef4b6b4f))
* **media:** self-own *arr keys, non-fatal seerr reg, secret preflights ([#422](https://github.com/dryvist/ansible-proxmox-apps/issues/422)) ([30802f0](https://github.com/dryvist/ansible-proxmox-apps/commit/30802f0e9da90ee719eb56630d352f4846efe46f))
* **media:** unblock downloads and complete last-mile media wiring ([#302](https://github.com/dryvist/ansible-proxmox-apps/issues/302)) ([b8da36a](https://github.com/dryvist/ansible-proxmox-apps/commit/b8da36a54168a04ffa6d70fdb7187f0b606603aa))
* **media:** unprivileged-LXC /data access, DHCP-first addressing, Plex apt, servarr wiring ([#413](https://github.com/dryvist/ansible-proxmox-apps/issues/413)) ([6b64c8b](https://github.com/dryvist/ansible-proxmox-apps/commit/6b64c8ba46de7ccb0f0bbd114f7b08b9cc7ca4dd))
* **mssql_docker:** set data dir owner to UID 10001 for SQL Server ([#178](https://github.com/dryvist/ansible-proxmox-apps/issues/178)) ([f948617](https://github.com/dryvist/ansible-proxmox-apps/commit/f948617a59910714e939d4d8359bb0c26700694a))
* **n8n_docker:** retry the owner-setup settings read on startup ([#669](https://github.com/dryvist/ansible-proxmox-apps/issues/669)) ([a4e5056](https://github.com/dryvist/ansible-proxmox-apps/commit/a4e5056ee116d00fe5d320a404c85145f2cdcfa7))
* **netmon:** make molecule pass + fix Starlink exporter image/flags ([#386](https://github.com/dryvist/ansible-proxmox-apps/issues/386)) ([a91086f](https://github.com/dryvist/ansible-proxmox-apps/commit/a91086fc2d4c71600b33c2b113cda26e2bf8a366))
* **ntp+hermes:** chrony container guard, router key, native pinned Hermes install ([#626](https://github.com/dryvist/ansible-proxmox-apps/issues/626)) ([7fc551a](https://github.com/dryvist/ansible-proxmox-apps/commit/7fc551a27a543b6dc7e1e43003bbbea98fe161c2))
* **ntp+servarr_wiring:** reliable LXC detection and Sonarr v4 quality profile ([a12173e](https://github.com/dryvist/ansible-proxmox-apps/commit/a12173e97bc4bd52ed15a4119cbce7d6a244795f))
* **ntp:** skip chrony service start in LXC; exclude download_vpn from apt proxy ([#366](https://github.com/dryvist/ansible-proxmox-apps/issues/366)) ([ddb411f](https://github.com/dryvist/ansible-proxmox-apps/commit/ddb411f2b30fc8f2823e845b465e4d01ae38755c))
* **ntp:** stage/validate/promote chrony config to fix permission-denied ([#647](https://github.com/dryvist/ansible-proxmox-apps/issues/647)) ([1e25354](https://github.com/dryvist/ansible-proxmox-apps/commit/1e25354a79f4cdd5ced86fb4d2781e8d2b58c361))
* **ollama:** create systemd drop-in dir before env override ([5f2e453](https://github.com/dryvist/ansible-proxmox-apps/commit/5f2e4530634adbb8867335418eddef0008f9c029))
* **ollama:** install curl/ca-certificates/zstd before Ollama install ([ecb4602](https://github.com/dryvist/ansible-proxmox-apps/commit/ecb46029ed79221d379176e39e45c1939cf80acd))
* **ollama:** join GPU device-owning groups by runtime stat, not fixed GIDs ([94da2cf](https://github.com/dryvist/ansible-proxmox-apps/commit/94da2cfe6ee4e737c5d36b900d3749e743f9182c))
* **open_webui:** install curl/ca-certificates before uv installer ([61d7cc1](https://github.com/dryvist/ansible-proxmox-apps/commit/61d7cc131b5771ff036341526f066ffb889c1241))
* **open_webui:** install sudo for become_user privilege drop ([b245e5a](https://github.com/dryvist/ansible-proxmox-apps/commit/b245e5a0f1614bcb6c592ee23e215d48931f2716))
* **openbao_secrets:** disable become on localhost-delegated probe tasks ([#644](https://github.com/dryvist/ansible-proxmox-apps/issues/644)) ([30d0f14](https://github.com/dryvist/ansible-proxmox-apps/commit/30d0f14fff8aaa2f491ffbaa443fef66549cfe76))
* **openbao:** remove mlock config, render policies on target, drop WAN apt dependency ([#523](https://github.com/dryvist/ansible-proxmox-apps/issues/523)) ([e379315](https://github.com/dryvist/ansible-proxmox-apps/commit/e379315a2f9adfdf1cd8b6c8acb80460667b34a5))
* **openbao:** upgrade to 2.5.5 (security fixes) ([#539](https://github.com/dryvist/ansible-proxmox-apps/issues/539)) ([de1ac1d](https://github.com/dryvist/ansible-proxmox-apps/commit/de1ac1d4921e7a38b534b6d31d0cbb27099be05d))
* pin all timezones to UTC, disallow custom zones ([#515](https://github.com/dryvist/ansible-proxmox-apps/issues/515)) ([390cd2b](https://github.com/dryvist/ansible-proxmox-apps/commit/390cd2be8147b2a42fe0d863f6204a72eaa00dc2))
* **plex:** publish claimed server to plex.tv so clients can discover it ([#427](https://github.com/dryvist/ansible-proxmox-apps/issues/427)) ([307805a](https://github.com/dryvist/ansible-proxmox-apps/commit/307805a13329e781cbb1e07a9e753ecbd6767a5f))
* **pre-commit:** exclude release-please CHANGELOG.md from markdownlint ([#266](https://github.com/dryvist/ansible-proxmox-apps/issues/266)) ([ad8b71c](https://github.com/dryvist/ansible-proxmox-apps/commit/ad8b71c5462705cbd38e2e7807da1ed401e3eb5b))
* **prometheus_stack:** unsafe_writes on prometheus.yml for Docker bind-mount inode stability ([#474](https://github.com/dryvist/ansible-proxmox-apps/issues/474)) ([a39e9b1](https://github.com/dryvist/ansible-proxmox-apps/commit/a39e9b19dc59deaa673ae76171976c023c3c80e9))
* **prometheus:** remote_write URL path + Splunk host from instance ([#471](https://github.com/dryvist/ansible-proxmox-apps/issues/471)) ([38bdf42](https://github.com/dryvist/ansible-proxmox-apps/commit/38bdf42f391735f5451b32ad382a9244fcd8ba49))
* remove claude-review workflow — replaced by Gemini + Copilot ([#154](https://github.com/dryvist/ansible-proxmox-apps/issues/154)) ([a9db8d2](https://github.com/dryvist/ansible-proxmox-apps/commit/a9db8d221f0bde14cb7cc7355ca846492e111f54))
* resolve E2E deployment blockers ([#153](https://github.com/dryvist/ansible-proxmox-apps/issues/153)) ([f83f333](https://github.com/dryvist/ansible-proxmox-apps/commit/f83f33390f915554e45592950af505986376703b))
* **schema:** accept FQDN in ingress ip field for DHCP-first guests ([#431](https://github.com/dryvist/ansible-proxmox-apps/issues/431)) ([44a31af](https://github.com/dryvist/ansible-proxmox-apps/commit/44a31af8d944692ce030694e57c57bb30dce4fd5))
* **seerr:** default new requests to a named quality profile, not "Any" ([#506](https://github.com/dryvist/ansible-proxmox-apps/issues/506)) ([8c79e44](https://github.com/dryvist/ansible-proxmox-apps/commit/8c79e4468df2e57d3e11914c9c62b900b17c587b))
* **servarr_wiring:** correct recycleBin API field (was recyclerBin, never applied) ([#511](https://github.com/dryvist/ansible-proxmox-apps/issues/511)) ([f1423b3](https://github.com/dryvist/ansible-proxmox-apps/commit/f1423b3ba2a1d9b985e511349dbf278793ccb533))
* **servarr:** set a valid auth method so the UI isn't walled off ([#305](https://github.com/dryvist/ansible-proxmox-apps/issues/305)) ([5798012](https://github.com/dryvist/ansible-proxmox-apps/commit/57980120b694ba69b68435a14336750c553c5cae))
* **site:** converge llamaindex after the LiteLLM router ([#545](https://github.com/dryvist/ansible-proxmox-apps/issues/545)) ([c588211](https://github.com/dryvist/ansible-proxmox-apps/commit/c5882112381c0491e3412e909b7e9f8657fe6fa5))
* **sortarr:** inject keys at runtime and support PVE subdomains ([#625](https://github.com/dryvist/ansible-proxmox-apps/issues/625)) ([4423a85](https://github.com/dryvist/ansible-proxmox-apps/commit/4423a85346b72a0d3b2230adb16bc10d65c12a6b))
* **sortarr:** persist session secret via file seeding ([#638](https://github.com/dryvist/ansible-proxmox-apps/issues/638)) ([cd79e0e](https://github.com/dryvist/ansible-proxmox-apps/commit/cd79e0ece8773ab0a451b5a602a7c9005b8a2c13))
* **sortarr:** persist Sortarr's config/secret-key under the bind-mounted data dir ([#608](https://github.com/dryvist/ansible-proxmox-apps/issues/608)) ([4acef57](https://github.com/dryvist/ansible-proxmox-apps/commit/4acef57862cb6acac4febb54ee7a26b569c979bc))
* stabilize OTEL boot and add apex A record ([#679](https://github.com/dryvist/ansible-proxmox-apps/issues/679)) ([be4aa90](https://github.com/dryvist/ansible-proxmox-apps/commit/be4aa908ea4a51fc32b97fe627435318c864483d))
* **syslog_forwarder:** start rsyslog in unprivileged LXC ([#433](https://github.com/dryvist/ansible-proxmox-apps/issues/433)) ([45b09e9](https://github.com/dryvist/ansible-proxmox-apps/commit/45b09e9c709bdcf46f340f796a830b0ecdac974a))
* **technitium_dns:** add Mac Studio A record from fixed IPs ([#675](https://github.com/dryvist/ansible-proxmox-apps/issues/675)) ([39b0fd5](https://github.com/dryvist/ansible-proxmox-apps/commit/39b0fd5ff836b0862434fc6e22d270830ccd59eb))
* **technitium_dns:** authenticate per node for HA secondaries ([#346](https://github.com/dryvist/ansible-proxmox-apps/issues/346)) ([d5fcbd2](https://github.com/dryvist/ansible-proxmox-apps/commit/d5fcbd26f14fbb70ac3627ccd905213043d2e808))
* **technitium_dns:** forward over encrypted DoH, disable EDNS Client Subnet ([#480](https://github.com/dryvist/ansible-proxmox-apps/issues/480)) ([71af1c2](https://github.com/dryvist/ansible-proxmox-apps/commit/71af1c2cf0ea1bab8b6d53bf6f87e4fb9380374f))
* **technitium_dns:** override ansible_become + fix Build A records loop ([#170](https://github.com/dryvist/ansible-proxmox-apps/issues/170)) ([a826633](https://github.com/dryvist/ansible-proxmox-apps/commit/a8266330d1fa4cb139f54db184f330c38411e880))
* **technitium_dns:** point dhcp-first guest A records at reserved_ip ([#401](https://github.com/dryvist/ansible-proxmox-apps/issues/401)) ([f840552](https://github.com/dryvist/ansible-proxmox-apps/commit/f840552f551ba23ea5cc5f355baad1b554b2aefd))
* **technitium_dns:** remove apex-zone-delete time bomb ([#654](https://github.com/dryvist/ansible-proxmox-apps/issues/654)) ([6a18cfb](https://github.com/dryvist/ansible-proxmox-apps/commit/6a18cfb1c664b0b066c66762a91dced6a541cff1))
* **technitium_dns:** stop the zone self-destruct and repoint the cribl-edge alias ([#592](https://github.com/dryvist/ansible-proxmox-apps/issues/592)) ([7490f79](https://github.com/dryvist/ansible-proxmox-apps/commit/7490f79d8de96247a9683019fc1e81931cfa76ea))
* **technitium_install:** correct API params for changePassword + createToken ([#166](https://github.com/dryvist/ansible-proxmox-apps/issues/166)) ([fde2fc9](https://github.com/dryvist/ansible-proxmox-apps/commit/fde2fc9954260e121b057416b3cc84832e4a14c2))
* **technitium:** stop printing the freshly-minted API token in converge output ([#684](https://github.com/dryvist/ansible-proxmox-apps/issues/684)) ([e41ea7b](https://github.com/dryvist/ansible-proxmox-apps/commit/e41ea7bb654b435a4f6f9a86b6d5964df2936638))
* **technitium:** use ?token= query param instead of X-Api-Token header ([#168](https://github.com/dryvist/ansible-proxmox-apps/issues/168)) ([2fa92c1](https://github.com/dryvist/ansible-proxmox-apps/commit/2fa92c1ea813fdd1a03b87bf060dd41e7d0d82dd))
* **telemetry:** make the router -&gt; Cribl -&gt; Langfuse trace path work end to end ([#590](https://github.com/dryvist/ansible-proxmox-apps/issues/590)) ([8cec408](https://github.com/dryvist/ansible-proxmox-apps/commit/8cec408f2dba4a7c6ce96747d113c45d373d9e3c))
* **tests:** add cribl_s2s to the template-render fixture service_ports ([#406](https://github.com/dryvist/ansible-proxmox-apps/issues/406)) ([1054499](https://github.com/dryvist/ansible-proxmox-apps/commit/1054499c4aba583c8e720d115ff0aa6f8e6f9206))
* **tests:** roll Cribl fixture image to :latest ([#260](https://github.com/dryvist/ansible-proxmox-apps/issues/260)) ([6dbf6d7](https://github.com/dryvist/ansible-proxmox-apps/commit/6dbf6d7203530ef04b603817975278c79aa50919))
* **traefik:** unprivileged-LXC systemd + HTTPS redirect + PROXMOX_SUBDOMAIN ingress base ([#316](https://github.com/dryvist/ansible-proxmox-apps/issues/316)) ([f33c73b](https://github.com/dryvist/ansible-proxmox-apps/commit/f33c73b29ced8cf50d7a10bd36e8e81050fd57be))
* **validate:** check cribl-edge.service not cribl.service ([#181](https://github.com/dryvist/ansible-proxmox-apps/issues/181)) ([9e3d6b7](https://github.com/dryvist/ansible-proxmox-apps/commit/9e3d6b7e992bf8d894e0916d25ab0ddc719071a4))

## [1.84.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.84.0...v1.84.1) (2026-07-08)


### Bug Fixes

* **cribl-edge:** finalize the unifi_fw split regex from live gateway samples ([#709](https://github.com/dryvist/ansible-proxmox-apps/issues/709)) ([510c759](https://github.com/dryvist/ansible-proxmox-apps/commit/510c75933f515ecfb45874f7d89986d64a50d72b))

## [1.84.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.83.0...v1.84.0) (2026-07-07)


### Features

* **llm:** route llama-swap + litellm logs to the homelab_llm AI listener ([#691](https://github.com/dryvist/ansible-proxmox-apps/issues/691)) ([aa1504f](https://github.com/dryvist/ansible-proxmox-apps/commit/aa1504f952fb1257132f0f96037bb1b29e85b14b))

## [1.83.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.82.0...v1.83.0) (2026-07-07)


### Features

* **dns:** export Technitium query logs to the dns syslog family ([#689](https://github.com/dryvist/ansible-proxmox-apps/issues/689)) ([9372bcf](https://github.com/dryvist/ansible-proxmox-apps/commit/9372bcff212db392c6fdfabeae9e13234e3faa92))
* **openbao:** enable the file audit device and ship it to openbao_audit ([#693](https://github.com/dryvist/ansible-proxmox-apps/issues/693)) ([1c9a8a2](https://github.com/dryvist/ansible-proxmox-apps/commit/1c9a8a233f4180d363628946359c049c58c6657e))

## [1.82.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.81.0...v1.82.0) (2026-07-07)


### Features

* **syslog:** per-program rsyslog routes + proxy family sourcetype split ([#690](https://github.com/dryvist/ansible-proxmox-apps/issues/690)) ([80b2538](https://github.com/dryvist/ansible-proxmox-apps/commit/80b2538fdf61ed12e5aefe094b85dc89e6e9339f))

## [1.81.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.80.0...v1.81.0) (2026-07-07)


### Features

* **cribl-edge:** split UniFi firewall/IPS traffic out of the unifi index ([#688](https://github.com/dryvist/ansible-proxmox-apps/issues/688)) ([ec2ad9a](https://github.com/dryvist/ansible-proxmox-apps/commit/ec2ad9a6a07071e2aaa659a93af8e5c9d4b7f4d6))

## [1.80.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.79.2...v1.80.0) (2026-07-07)


### Features

* **ai-ingest:** HAProxy + Cribl Stream fan-in for AI/LLM log sources ([#687](https://github.com/dryvist/ansible-proxmox-apps/issues/687)) ([23ac78d](https://github.com/dryvist/ansible-proxmox-apps/commit/23ac78d71fc18ef79f8144674aa53f7af9de3cba))

## [1.79.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.79.1...v1.79.2) (2026-07-07)


### Bug Fixes

* **llm_router:** drop aliases whose backends are no longer served ([#699](https://github.com/dryvist/ansible-proxmox-apps/issues/699)) ([c23936a](https://github.com/dryvist/ansible-proxmox-apps/commit/c23936a21ef2d6980f6b1411ab06995604742492))

## [1.79.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.79.0...v1.79.1) (2026-07-07)


### Bug Fixes

* **ai:** correct Hermes brain docs and OpenBao ai/llm KV path ([#696](https://github.com/dryvist/ansible-proxmox-apps/issues/696)) ([a059664](https://github.com/dryvist/ansible-proxmox-apps/commit/a059664d790e56642b72bf45d2b68ff7a3259ad3))

## [1.79.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.78.1...v1.79.0) (2026-07-07)


### Features

* **hermes:** raise the output-token envelope to the serving cap (32768) ([#683](https://github.com/dryvist/ansible-proxmox-apps/issues/683)) ([b579ae9](https://github.com/dryvist/ansible-proxmox-apps/commit/b579ae9053ab4546b5750e0344bc4750009560a6))


### Bug Fixes

* **technitium:** stop printing the freshly-minted API token in converge output ([#684](https://github.com/dryvist/ansible-proxmox-apps/issues/684)) ([e41ea7b](https://github.com/dryvist/ansible-proxmox-apps/commit/e41ea7bb654b435a4f6f9a86b6d5964df2936638))

## [1.78.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.78.0...v1.78.1) (2026-07-07)


### Bug Fixes

* stabilize OTEL boot and add apex A record ([#679](https://github.com/dryvist/ansible-proxmox-apps/issues/679)) ([be4aa90](https://github.com/dryvist/ansible-proxmox-apps/commit/be4aa908ea4a51fc32b97fe627435318c864483d))

## [1.78.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.77.1...v1.78.0) (2026-07-07)


### Features

* **langfuse_docker:** provision local LLM provider ([#663](https://github.com/dryvist/ansible-proxmox-apps/issues/663)) ([0904a33](https://github.com/dryvist/ansible-proxmox-apps/commit/0904a33f62ecbec4e800e6454d871b93d5feacba))


### Bug Fixes

* **e2e:** improve Cribl and macOS diagnostics ([#666](https://github.com/dryvist/ansible-proxmox-apps/issues/666)) ([33f0be8](https://github.com/dryvist/ansible-proxmox-apps/commit/33f0be8633e54021d425b1aad182de1e1f133ac0))

## [1.77.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.77.0...v1.77.1) (2026-07-07)


### Bug Fixes

* **technitium_dns:** add Mac Studio A record from fixed IPs ([#675](https://github.com/dryvist/ansible-proxmox-apps/issues/675)) ([39b0fd5](https://github.com/dryvist/ansible-proxmox-apps/commit/39b0fd5ff836b0862434fc6e22d270830ccd59eb))

## [1.77.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.76.3...v1.77.0) (2026-07-07)


### Features

* **hermes_agent:** seed daily Slack status cron ([fd4a36d](https://github.com/dryvist/ansible-proxmox-apps/commit/fd4a36df48575b42a6984c9e123a166949426f1b))

## [1.76.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.76.2...v1.76.3) (2026-07-07)


### Bug Fixes

* **llm_router:** propagate model context windows ([#664](https://github.com/dryvist/ansible-proxmox-apps/issues/664)) ([547e2cd](https://github.com/dryvist/ansible-proxmox-apps/commit/547e2cd5b67545729bf1297253ca24f98459689d))

## [1.76.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.76.1...v1.76.2) (2026-07-07)


### Bug Fixes

* **inventory:** scope the shared OTEL endpoint to all hosts, not just ai_orchestration_group ([#673](https://github.com/dryvist/ansible-proxmox-apps/issues/673)) ([585def5](https://github.com/dryvist/ansible-proxmox-apps/commit/585def5c254766b511dbc39314ad6d31042f8692))
* **langgraph:** render pyproject.toml with valid TOML comments ([#670](https://github.com/dryvist/ansible-proxmox-apps/issues/670)) ([39fbec8](https://github.com/dryvist/ansible-proxmox-apps/commit/39fbec8a2ad541755e0ad25fe8efc3a736c0d32a))

## [1.76.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.76.0...v1.76.1) (2026-07-07)


### Bug Fixes

* **n8n_docker:** retry the owner-setup settings read on startup ([#669](https://github.com/dryvist/ansible-proxmox-apps/issues/669)) ([a4e5056](https://github.com/dryvist/ansible-proxmox-apps/commit/a4e5056ee116d00fe5d320a404c85145f2cdcfa7))

## [1.76.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.75.0...v1.76.0) (2026-07-07)


### Features

* **telemetry:** instrument hermes_agent + open_webui via Cribl OTLP ([#665](https://github.com/dryvist/ansible-proxmox-apps/issues/665)) ([353cf77](https://github.com/dryvist/ansible-proxmox-apps/commit/353cf77849a21244fe6cfd1139407da63690b3e9))

## [1.75.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.74.7...v1.75.0) (2026-07-07)


### Features

* **ai:** n8n + LangGraph roles for the AI orchestration tier ([#660](https://github.com/dryvist/ansible-proxmox-apps/issues/660)) ([6ad0e3d](https://github.com/dryvist/ansible-proxmox-apps/commit/6ad0e3dc974ff154195d0e4bb6fbc4930e2e3813))

## [1.74.7](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.74.6...v1.74.7) (2026-07-07)


### Bug Fixes

* **llm:** stop Hermes brain 400s and router 500s ([#658](https://github.com/dryvist/ansible-proxmox-apps/issues/658)) ([224434e](https://github.com/dryvist/ansible-proxmox-apps/commit/224434ee62f235f951f1082cc47e96597d8d4881))

## [1.74.6](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.74.5...v1.74.6) (2026-07-06)


### Bug Fixes

* **hermes-agent:** cap model.max_tokens to stop context-overflow death loop ([#656](https://github.com/dryvist/ansible-proxmox-apps/issues/656)) ([31d1cdf](https://github.com/dryvist/ansible-proxmox-apps/commit/31d1cdf03a96f395449ce8a70afe6538b24ff26d))

## [1.74.5](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.74.4...v1.74.5) (2026-07-06)


### Bug Fixes

* **technitium_dns:** remove apex-zone-delete time bomb ([#654](https://github.com/dryvist/ansible-proxmox-apps/issues/654)) ([6a18cfb](https://github.com/dryvist/ansible-proxmox-apps/commit/6a18cfb1c664b0b066c66762a91dced6a541cff1))

## [1.74.4](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.74.3...v1.74.4) (2026-07-06)


### Bug Fixes

* **llm_router,hermes_agent:** advertise Qwen3-Coder context window; fix Hermes alias ([#646](https://github.com/dryvist/ansible-proxmox-apps/issues/646)) ([4271393](https://github.com/dryvist/ansible-proxmox-apps/commit/427139383c2df5ae127df811068e4dc598309a24))

## [1.74.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.74.2...v1.74.3) (2026-07-06)


### Bug Fixes

* **haproxy:** flush pending config reloads before verifying listeners ([#649](https://github.com/dryvist/ansible-proxmox-apps/issues/649)) ([1d077a8](https://github.com/dryvist/ansible-proxmox-apps/commit/1d077a85cf700670d65125607d0a63143e718630))

## [1.74.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.74.1...v1.74.2) (2026-07-06)


### Bug Fixes

* **ntp:** stage/validate/promote chrony config to fix permission-denied ([#647](https://github.com/dryvist/ansible-proxmox-apps/issues/647)) ([1e25354](https://github.com/dryvist/ansible-proxmox-apps/commit/1e25354a79f4cdd5ced86fb4d2781e8d2b58c361))

## [1.74.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.74.0...v1.74.1) (2026-07-06)


### Bug Fixes

* **openbao_secrets:** disable become on localhost-delegated probe tasks ([#644](https://github.com/dryvist/ansible-proxmox-apps/issues/644)) ([30d0f14](https://github.com/dryvist/ansible-proxmox-apps/commit/30d0f14fff8aaa2f491ffbaa443fef66549cfe76))

## [1.74.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.73.0...v1.74.0) (2026-07-06)


### Features

* **hermes_agent:** wire Slack gateway (Socket Mode) ([#641](https://github.com/dryvist/ansible-proxmox-apps/issues/641)) ([3b5916c](https://github.com/dryvist/ansible-proxmox-apps/commit/3b5916c5d43f78a743e7d05a7a320c690eccf508))

## [1.73.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.72.2...v1.73.0) (2026-07-06)


### Features

* **dr:** keepalived ingress VIP + OpenBao client failover ([#640](https://github.com/dryvist/ansible-proxmox-apps/issues/640)) ([7427386](https://github.com/dryvist/ansible-proxmox-apps/commit/74273865f37ebd38364cd329a7c0a4565d5e57e3))

## [1.72.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.72.1...v1.72.2) (2026-07-06)


### Bug Fixes

* **sortarr:** persist session secret via file seeding ([#638](https://github.com/dryvist/ansible-proxmox-apps/issues/638)) ([cd79e0e](https://github.com/dryvist/ansible-proxmox-apps/commit/cd79e0ece8773ab0a451b5a602a7c9005b8a2c13))

## [1.72.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.72.0...v1.72.1) (2026-07-06)


### Bug Fixes

* **agent_exec:** correct LangChain instrumentor import casing ([6becd87](https://github.com/dryvist/ansible-proxmox-apps/commit/6becd8729609f25db7669c705a078f2e326d93a5))

## [1.72.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.71.4...v1.72.0) (2026-07-06)


### Features

* **hermes_agent:** repoint brain to Qwen3-Coder-30B-A3B on Mac Studio ([#634](https://github.com/dryvist/ansible-proxmox-apps/issues/634)) ([52be4fa](https://github.com/dryvist/ansible-proxmox-apps/commit/52be4fa2867bec4e57cb31a9096d005b5844fd09))

## [1.71.4](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.71.3...v1.71.4) (2026-07-06)


### Bug Fixes

* **hermes_agent:** use gateway run --replace instead of gateway start ([#632](https://github.com/dryvist/ansible-proxmox-apps/issues/632)) ([56abf5f](https://github.com/dryvist/ansible-proxmox-apps/commit/56abf5f22f2c65852d03ceb6899ee3a5b3e9c1fe))

## [1.71.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.71.2...v1.71.3) (2026-07-06)


### Bug Fixes

* **llama_cpp:** remove hermes-4-14b and guardrail against &gt;=14B on llm-fast ([#629](https://github.com/dryvist/ansible-proxmox-apps/issues/629)) ([035defd](https://github.com/dryvist/ansible-proxmox-apps/commit/035defd7fbd950123f09b2e4f541f0284b69ff6a))

## [1.71.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.71.1...v1.71.2) (2026-07-06)


### Bug Fixes

* **ntp+hermes:** chrony container guard, router key, native pinned Hermes install ([#626](https://github.com/dryvist/ansible-proxmox-apps/issues/626)) ([7fc551a](https://github.com/dryvist/ansible-proxmox-apps/commit/7fc551a27a543b6dc7e1e43003bbbea98fe161c2))

## [1.71.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.71.0...v1.71.1) (2026-07-06)


### Bug Fixes

* **sortarr:** inject keys at runtime and support PVE subdomains ([#625](https://github.com/dryvist/ansible-proxmox-apps/issues/625)) ([4423a85](https://github.com/dryvist/ansible-proxmox-apps/commit/4423a85346b72a0d3b2230adb16bc10d65c12a6b))

## [1.71.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.70.0...v1.71.0) (2026-07-06)


### Features

* **llm_router,llama_cpp:** expose Qwen 3.6 models and map Claude Code aliases ([#624](https://github.com/dryvist/ansible-proxmox-apps/issues/624)) ([33afac8](https://github.com/dryvist/ansible-proxmox-apps/commit/33afac884bcac86ab20b6d2292bede50b77ff52c))

## [1.70.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.69.0...v1.70.0) (2026-07-05)


### Features

* provision Dify local LLM models ([#617](https://github.com/dryvist/ansible-proxmox-apps/issues/617)) ([678d350](https://github.com/dryvist/ansible-proxmox-apps/commit/678d3502e1fc9c3659f1af4cd69eb496b6fb8ace))

## [1.69.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.68.1...v1.69.0) (2026-07-05)


### Features

* **langflow:** source secrets from OpenBao, not Doppler ([#613](https://github.com/dryvist/ansible-proxmox-apps/issues/613)) ([563d14a](https://github.com/dryvist/ansible-proxmox-apps/commit/563d14a3d98a0f6e3b258a57860db17d95688da5))

## [1.68.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.68.0...v1.68.1) (2026-07-05)


### Bug Fixes

* **llm_router,open_webui:** return 401 not 500 on auth failure; make env API key authoritative ([#614](https://github.com/dryvist/ansible-proxmox-apps/issues/614)) ([d36bd21](https://github.com/dryvist/ansible-proxmox-apps/commit/d36bd216ab52761d8b8c9670c3bc30e0908aa72a))

## [1.68.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.67.2...v1.68.0) (2026-07-05)


### Features

* **langfuse:** source secrets from OpenBao, not Doppler ([#611](https://github.com/dryvist/ansible-proxmox-apps/issues/611)) ([5e94cc0](https://github.com/dryvist/ansible-proxmox-apps/commit/5e94cc0e3fab1bc7e6b3fe0452b2b255c53d3c53))

## [1.67.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.67.1...v1.67.2) (2026-07-05)


### Bug Fixes

* **sortarr:** persist Sortarr's config/secret-key under the bind-mounted data dir ([#608](https://github.com/dryvist/ansible-proxmox-apps/issues/608)) ([4acef57](https://github.com/dryvist/ansible-proxmox-apps/commit/4acef57862cb6acac4febb54ee7a26b569c979bc))

## [1.67.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.67.0...v1.67.1) (2026-07-05)


### Bug Fixes

* **llm_router:** map large-tier aliases to the gate's real model ids ([#606](https://github.com/dryvist/ansible-proxmox-apps/issues/606)) ([c09bb88](https://github.com/dryvist/ansible-proxmox-apps/commit/c09bb8857534e96f32ca393bc09bf5e3ab09555c))

## [1.67.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.66.2...v1.67.0) (2026-07-05)


### Features

* **media:** add sortarr role for the Sortarr insights dashboard ([e53ecc1](https://github.com/dryvist/ansible-proxmox-apps/commit/e53ecc11041440506f8585a38f384aede93c7785))

## [1.66.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.66.1...v1.66.2) (2026-07-05)


### Bug Fixes

* **llm_router:** dial the llm-large gate at its apex-level alias ([#603](https://github.com/dryvist/ansible-proxmox-apps/issues/603)) ([ae2811a](https://github.com/dryvist/ansible-proxmox-apps/commit/ae2811aa53e24b5e9c15b028a3957d0cd38b2e99))

## [1.66.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.66.0...v1.66.1) (2026-07-05)


### Bug Fixes

* **technitium_dns:** stop the zone self-destruct and repoint the cribl-edge alias ([#592](https://github.com/dryvist/ansible-proxmox-apps/issues/592)) ([7490f79](https://github.com/dryvist/ansible-proxmox-apps/commit/7490f79d8de96247a9683019fc1e81931cfa76ea))

## [1.66.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.65.5...v1.66.0) (2026-07-05)


### Features

* **ui:** headless admin provisioning for Open WebUI and Dify + dify data-dir ownership fixes ([#591](https://github.com/dryvist/ansible-proxmox-apps/issues/591)) ([13eab19](https://github.com/dryvist/ansible-proxmox-apps/commit/13eab1906e453a1f2775cd08aaeb51d734238347))

## [1.65.5](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.65.4...v1.65.5) (2026-07-05)


### Bug Fixes

* **cribl:** send Splunk HEC through the dedicated splunk-hec ingress ([#595](https://github.com/dryvist/ansible-proxmox-apps/issues/595)) ([821d723](https://github.com/dryvist/ansible-proxmox-apps/commit/821d723bc7c0ef73756fb9d484e80b08a65a0e41))

## [1.65.4](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.65.3...v1.65.4) (2026-07-05)


### Bug Fixes

* **llama_cpp:** stat-gate GGUF staging so existing models are never re-downloaded ([#593](https://github.com/dryvist/ansible-proxmox-apps/issues/593)) ([35ae8ef](https://github.com/dryvist/ansible-proxmox-apps/commit/35ae8eff7aecab89f52134821cff640ff02a3f8c))

## [1.65.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.65.2...v1.65.3) (2026-07-05)


### Bug Fixes

* **telemetry:** make the router -&gt; Cribl -&gt; Langfuse trace path work end to end ([#590](https://github.com/dryvist/ansible-proxmox-apps/issues/590)) ([8cec408](https://github.com/dryvist/ansible-proxmox-apps/commit/8cec408f2dba4a7c6ce96747d113c45d373d9e3c))

## [1.65.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.65.1...v1.65.2) (2026-07-05)


### Bug Fixes

* freeze llm-fast GPU serving + drop its router deployments until the host fault is resolved ([#586](https://github.com/dryvist/ansible-proxmox-apps/issues/586)) ([6177bc5](https://github.com/dryvist/ansible-proxmox-apps/commit/6177bc53779651060d11cc8308c1e3bea9f9fa20))

## [1.65.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.65.0...v1.65.1) (2026-07-05)


### Bug Fixes

* **llm_router:** passive health recovery by default ([#583](https://github.com/dryvist/ansible-proxmox-apps/issues/583)) ([701b884](https://github.com/dryvist/ansible-proxmox-apps/commit/701b884362942c60a32ec9a6bd607a404f0983af))

## [1.65.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.64.1...v1.65.0) (2026-07-04)


### Features

* **cribl_edge:** OTLP source + Langfuse destination for LLM fabric traces ([#581](https://github.com/dryvist/ansible-proxmox-apps/issues/581)) ([851e8bf](https://github.com/dryvist/ansible-proxmox-apps/commit/851e8bf2e53d60e1e2e6d7ad1780c8cb3806d5ab))

## [1.64.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.64.0...v1.64.1) (2026-07-04)


### Bug Fixes

* **llama_cpp:** swap chat models instead of full co-residency; drop no-mmap ([#577](https://github.com/dryvist/ansible-proxmox-apps/issues/577)) ([7522448](https://github.com/dryvist/ansible-proxmox-apps/commit/752244804adc5ce860cf03c93174d91bd24508c9))

## [1.64.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.63.0...v1.64.0) (2026-07-04)


### Features

* **langfuse:** headless first-run provisioning via LANGFUSE_INIT_* ([#578](https://github.com/dryvist/ansible-proxmox-apps/issues/578)) ([0672c03](https://github.com/dryvist/ansible-proxmox-apps/commit/0672c03954c584655ee028448533e23f5a490da7))

## [1.63.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.62.0...v1.63.0) (2026-07-04)


### Features

* **media:** sticky failover to a backup VPN tunnel endpoint ([43fd7f0](https://github.com/dryvist/ansible-proxmox-apps/commit/43fd7f0188be7229f5166e526c19ea2836c56765))

## [1.62.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.61.1...v1.62.0) (2026-07-04)


### Features

* **dns:** llm-large CNAME to the Studio gate host ([#573](https://github.com/dryvist/ansible-proxmox-apps/issues/573)) ([956a381](https://github.com/dryvist/ansible-proxmox-apps/commit/956a381fab37da736b0f3b094ee3922e9c160da9))

## [1.61.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.61.0...v1.61.1) (2026-07-04)


### Bug Fixes

* **dify:** web SSR needs absolute API URLs ([#571](https://github.com/dryvist/ansible-proxmox-apps/issues/571)) ([cfa832e](https://github.com/dryvist/ansible-proxmox-apps/commit/cfa832e64ec054c552307f9e9461f4e394738288))

## [1.61.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.60.4...v1.61.0) (2026-07-04)


### Features

* **openbao:** generalize openbao_secrets to per-domain fetch ([#542](https://github.com/dryvist/ansible-proxmox-apps/issues/542)) ([200d767](https://github.com/dryvist/ansible-proxmox-apps/commit/200d76732cbf67f3131566887a94551481fa6509))

## [1.60.4](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.60.3...v1.60.4) (2026-07-04)


### Bug Fixes

* **llama_cpp:** flash-attn flag requires a value in current llama.cpp ([#566](https://github.com/dryvist/ansible-proxmox-apps/issues/566)) ([a95dfef](https://github.com/dryvist/ansible-proxmox-apps/commit/a95dfef76b6fe6f0f8b1349c0d6e102b671a2159))

## [1.60.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.60.2...v1.60.3) (2026-07-04)


### Bug Fixes

* **ci:** add YAML document-start to two issue-automation workflows ([#564](https://github.com/dryvist/ansible-proxmox-apps/issues/564)) ([de2d4f4](https://github.com/dryvist/ansible-proxmox-apps/commit/de2d4f4592d95b733b18df9a7733d101e0b36f11))

## [1.60.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.60.1...v1.60.2) (2026-07-04)


### Bug Fixes

* **llama_cpp:** install libgomp1 runtime dependency ([#563](https://github.com/dryvist/ansible-proxmox-apps/issues/563)) ([6d33403](https://github.com/dryvist/ansible-proxmox-apps/commit/6d33403f5b8d096b6a7a40823a258b21f2f4b6b4))

## [1.60.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.60.0...v1.60.1) (2026-07-04)


### Bug Fixes

* **inventory-schema:** accept non-apex multi-backend ingress pools ([#560](https://github.com/dryvist/ansible-proxmox-apps/issues/560)) ([a2c4e14](https://github.com/dryvist/ansible-proxmox-apps/commit/a2c4e14a7540c9707a7847775a3e8e83fc4f2ec3))

## [1.60.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.59.2...v1.60.0) (2026-07-04)


### Features

* **openbao:** automated raft snapshot timer + seal/liveness alerting ([#553](https://github.com/dryvist/ansible-proxmox-apps/issues/553)) ([493eeb0](https://github.com/dryvist/ansible-proxmox-apps/commit/493eeb0150998fbf948f3706b9ac7d1027a0b363))

## [1.59.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.59.1...v1.59.2) (2026-07-04)


### Bug Fixes

* **llama_cpp:** preserve SONAME symlinks; self-healing install gate ([#556](https://github.com/dryvist/ansible-proxmox-apps/issues/556)) ([f21934e](https://github.com/dryvist/ansible-proxmox-apps/commit/f21934e2951d17c8d8a9fb74f01722fe80883fdb))

## [1.59.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.59.0...v1.59.1) (2026-07-04)


### Bug Fixes

* correct stale reusable refs, normalize resolver, add backlog sweep ([#554](https://github.com/dryvist/ansible-proxmox-apps/issues/554)) ([25c062d](https://github.com/dryvist/ansible-proxmox-apps/commit/25c062d610bc6fe48576ff78b1115c5ae3c10591))

## [1.59.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.58.6...v1.59.0) (2026-07-04)


### Features

* **media:** persist download-queue state on the shared data volume ([6de9808](https://github.com/dryvist/ansible-proxmox-apps/commit/6de9808727ee1151b1ea027ac6a6342a3216c592))

## [1.58.6](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.58.5...v1.58.6) (2026-07-04)


### Bug Fixes

* **llama_cpp:** escape-proof asset regexes ([#550](https://github.com/dryvist/ansible-proxmox-apps/issues/550)) ([07eca1e](https://github.com/dryvist/ansible-proxmox-apps/commit/07eca1e2bba6f48514ddd3f4a762af37f8d759b1))

## [1.58.5](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.58.4...v1.58.5) (2026-07-04)


### Bug Fixes

* **llama_cpp:** tolerate asset-less latest release; CPU standby host_vars ([#547](https://github.com/dryvist/ansible-proxmox-apps/issues/547)) ([30c635a](https://github.com/dryvist/ansible-proxmox-apps/commit/30c635aaba39a475704bbd1c99bbf128411d30f7))

## [1.58.4](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.58.3...v1.58.4) (2026-07-04)


### Bug Fixes

* **site:** converge llamaindex after the LiteLLM router ([#545](https://github.com/dryvist/ansible-proxmox-apps/issues/545)) ([c588211](https://github.com/dryvist/ansible-proxmox-apps/commit/c5882112381c0491e3412e909b7e9f8657fe6fa5))

## [1.58.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.58.2...v1.58.3) (2026-07-04)


### Bug Fixes

* **openbao:** upgrade to 2.5.5 (security fixes) ([#539](https://github.com/dryvist/ansible-proxmox-apps/issues/539)) ([de1ac1d](https://github.com/dryvist/ansible-proxmox-apps/commit/de1ac1d4921e7a38b534b6d31d0cbb27099be05d))

## [1.58.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.58.1...v1.58.2) (2026-07-04)


### Bug Fixes

* **llamaindex:** embeddings via the fabric router, retire local Ollama ([#541](https://github.com/dryvist/ansible-proxmox-apps/issues/541)) ([0223b61](https://github.com/dryvist/ansible-proxmox-apps/commit/0223b611cab83af0f7b7337bffb7f7909fa39410))

## [1.58.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.58.0...v1.58.1) (2026-07-04)


### Bug Fixes

* **inventory-contract:** vm_entry ip accepts FQDN like container_entry ([#537](https://github.com/dryvist/ansible-proxmox-apps/issues/537)) ([cd89001](https://github.com/dryvist/ansible-proxmox-apps/commit/cd89001071c7e811d2180a076b2891c9095aa837))

## [1.58.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.57.0...v1.58.0) (2026-07-04)


### Features

* **technitium_dns:** prune retired guest A records ([#535](https://github.com/dryvist/ansible-proxmox-apps/issues/535)) ([a281c92](https://github.com/dryvist/ansible-proxmox-apps/commit/a281c927c4327d0be256409ac4c5555663baf92f))

## [1.57.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.56.0...v1.57.0) (2026-07-03)


### Features

* **github-runner:** add dryvist/tofu-github runner for Terrakube CI ([#529](https://github.com/dryvist/ansible-proxmox-apps/issues/529)) ([5ceeed1](https://github.com/dryvist/ansible-proxmox-apps/commit/5ceeed1f7a1e5a1a4eed2880934e6c5d1820807c))
* **openbao:** add openbao_secrets role, migrate AI secrets bao-first ([#533](https://github.com/dryvist/ansible-proxmox-apps/issues/533)) ([8421a3d](https://github.com/dryvist/ansible-proxmox-apps/commit/8421a3d470873676e5b49d3af5d5c515b6518aa7))


### Bug Fixes

* **ci:** add YAML document start to ai-pr-care workflow ([#531](https://github.com/dryvist/ansible-proxmox-apps/issues/531)) ([7d2c366](https://github.com/dryvist/ansible-proxmox-apps/commit/7d2c366a46c8ebe13f45a09c29fa3b08465a1fc0))

## [1.56.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.55.0...v1.56.0) (2026-07-03)


### Features

* **llm:** llama.cpp light tier + LiteLLM router; repoint consumers ([#530](https://github.com/dryvist/ansible-proxmox-apps/issues/530)) ([216d2b9](https://github.com/dryvist/ansible-proxmox-apps/commit/216d2b9d7af693a961d36bd9496b9df26418e18a))

## [1.55.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.54.2...v1.55.0) (2026-07-03)


### Features

* add AI PR care caller (dep review + release highlights) ([#527](https://github.com/dryvist/ansible-proxmox-apps/issues/527)) ([b40b49f](https://github.com/dryvist/ansible-proxmox-apps/commit/b40b49f509f537ab8c9557105fa65204bf4f09b5))

## [1.54.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.54.1...v1.54.2) (2026-07-02)


### Bug Fixes

* **openbao:** remove mlock config, render policies on target, drop WAN apt dependency ([#523](https://github.com/dryvist/ansible-proxmox-apps/issues/523)) ([e379315](https://github.com/dryvist/ansible-proxmox-apps/commit/e379315a2f9adfdf1cd8b6c8acb80460667b34a5))

## [1.54.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.54.0...v1.54.1) (2026-07-02)


### Bug Fixes

* **inventory:** localhost loader discovers a boto3-capable interpreter ([#521](https://github.com/dryvist/ansible-proxmox-apps/issues/521)) ([1e70003](https://github.com/dryvist/ansible-proxmox-apps/commit/1e70003bb2224ac9d003335b12d9e306cdc48b75))

## [1.54.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.53.0...v1.54.0) (2026-07-01)


### Features

* **download_vpn:** unprivileged-LXC qBittorrent config via runuser + gated restart ([#501](https://github.com/dryvist/ansible-proxmox-apps/issues/501)) ([cbad3d6](https://github.com/dryvist/ansible-proxmox-apps/commit/cbad3d69a406cfffd6c25e579e9be21998b3ecda))

## [1.53.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.52.1...v1.53.0) (2026-06-29)


### Features

* **ai:** AI orchestration roles (Dify/LangFlow/CrewAI) + Langfuse ([#509](https://github.com/dryvist/ansible-proxmox-apps/issues/509)) ([470f839](https://github.com/dryvist/ansible-proxmox-apps/commit/470f8396baf86673ed61f04a011ebf7080172e45))

## [1.52.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.52.0...v1.52.1) (2026-06-28)


### Bug Fixes

* pin all timezones to UTC, disallow custom zones ([#515](https://github.com/dryvist/ansible-proxmox-apps/issues/515)) ([390cd2b](https://github.com/dryvist/ansible-proxmox-apps/commit/390cd2be8147b2a42fe0d863f6204a72eaa00dc2))

## [1.52.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.51.2...v1.52.0) (2026-06-27)


### Features

* **download_vpn:** seed-then-clean qBittorrent policy (ratio 10 / 45d / 14d inactive) ([#510](https://github.com/dryvist/ansible-proxmox-apps/issues/510)) ([dcb6e37](https://github.com/dryvist/ansible-proxmox-apps/commit/dcb6e371a8476de101811b191b5970a84571ad48))


### Bug Fixes

* **servarr_wiring:** correct recycleBin API field (was recyclerBin, never applied) ([#511](https://github.com/dryvist/ansible-proxmox-apps/issues/511)) ([f1423b3](https://github.com/dryvist/ansible-proxmox-apps/commit/f1423b3ba2a1d9b985e511349dbf278793ccb533))

## [1.51.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.51.1...v1.51.2) (2026-06-27)


### Bug Fixes

* **seerr:** default new requests to a named quality profile, not "Any" ([#506](https://github.com/dryvist/ansible-proxmox-apps/issues/506)) ([8c79e44](https://github.com/dryvist/ansible-proxmox-apps/commit/8c79e4468df2e57d3e11914c9c62b900b17c587b))

## [1.51.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.51.0...v1.51.1) (2026-06-27)


### Bug Fixes

* **idrac:** anon-read bucket + default build URL to RustFS mirror ([#504](https://github.com/dryvist/ansible-proxmox-apps/issues/504)) ([3a4e08f](https://github.com/dryvist/ansible-proxmox-apps/commit/3a4e08f5b38a9a5bc866b9fbe61cd93c08f00b89))

## [1.51.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.50.0...v1.51.0) (2026-06-27)


### Features

* **openbao:** 3-node Raft HA + on-prem static-key unseal + AI RBAC ([#500](https://github.com/dryvist/ansible-proxmox-apps/issues/500)) ([e03bcfe](https://github.com/dryvist/ansible-proxmox-apps/commit/e03bcfe8a77f8494151224c334e1870ee9259fae))

## [1.50.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.49.1...v1.50.0) (2026-06-26)


### Features

* **object-storage:** add artifacts + idrac buckets, repoint technitium off minio ([#497](https://github.com/dryvist/ansible-proxmox-apps/issues/497)) ([e213cf0](https://github.com/dryvist/ansible-proxmox-apps/commit/e213cf04edff131a59dfd26a588451e1b3b4ad64))

## [1.49.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.49.0...v1.49.1) (2026-06-26)


### Bug Fixes

* **cribl:** serve tarball from object-storage (RustFS), not minio ([#496](https://github.com/dryvist/ansible-proxmox-apps/issues/496)) ([b560a5c](https://github.com/dryvist/ansible-proxmox-apps/commit/b560a5c3af423faa3a7b7464c22831d07bfa144b))

## [1.49.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.48.1...v1.49.0) (2026-06-25)


### Features

* **hermes-agent:** deploy the NousResearch autonomous agent (headless LXC role) ([#492](https://github.com/dryvist/ansible-proxmox-apps/issues/492)) ([4797065](https://github.com/dryvist/ansible-proxmox-apps/commit/4797065fa95d190eb630422853e4d32189151646))

## [1.48.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.48.0...v1.48.1) (2026-06-23)


### Bug Fixes

* **technitium_dns:** forward over encrypted DoH, disable EDNS Client Subnet ([#480](https://github.com/dryvist/ansible-proxmox-apps/issues/480)) ([71af1c2](https://github.com/dryvist/ansible-proxmox-apps/commit/71af1c2cf0ea1bab8b6d53bf6f87e4fb9380374f))

## [1.48.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.47.1...v1.48.0) (2026-06-23)


### Features

* **plex:** warn loudly when the config dir is not on a persistent mount ([#461](https://github.com/dryvist/ansible-proxmox-apps/issues/461)) ([a2e8cb6](https://github.com/dryvist/ansible-proxmox-apps/commit/a2e8cb6e355a45f6962a8138b5c55c54321a0a33))

## [1.47.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.47.0...v1.47.1) (2026-06-21)


### Bug Fixes

* **download_vpn:** qBittorrent bandwidth/queue config + service auto-recovery ([#481](https://github.com/dryvist/ansible-proxmox-apps/issues/481)) ([f59c7cd](https://github.com/dryvist/ansible-proxmox-apps/commit/f59c7cd5604cd275ca89e84432cc4cd4fb2fa04d))

## [1.47.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.46.1...v1.47.0) (2026-06-21)


### Features

* **ci:** re-validate inventory data contract on upstream release ([#487](https://github.com/dryvist/ansible-proxmox-apps/issues/487)) ([e7bed6e](https://github.com/dryvist/ansible-proxmox-apps/commit/e7bed6e804616a4b71912e08865dc68b2315fbac))

## [1.46.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.46.0...v1.46.1) (2026-06-20)


### Bug Fixes

* **cribl:** coerce non-finite netmon metric values; rename index to netmon_metrics ([#485](https://github.com/dryvist/ansible-proxmox-apps/issues/485)) ([a8a8db4](https://github.com/dryvist/ansible-proxmox-apps/commit/a8a8db4cc7504061bd4612bd548ca3483ef2ef8e))

## [1.46.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.45.3...v1.46.0) (2026-06-16)


### Features

* **cribl:** per-index HEC outputs (one index = one token) ([#465](https://github.com/dryvist/ansible-proxmox-apps/issues/465)) ([719dea0](https://github.com/dryvist/ansible-proxmox-apps/commit/719dea02f0621a317357293c1b4ac216ae144fe0))

## [1.45.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.45.2...v1.45.3) (2026-06-16)


### Bug Fixes

* **cribl_stream:** add required prometheusAPI field to prometheus_rw input ([#476](https://github.com/dryvist/ansible-proxmox-apps/issues/476)) ([2826463](https://github.com/dryvist/ansible-proxmox-apps/commit/2826463ad0f2370d4186ce51811e1baf4123bc6a))

## [1.45.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.45.1...v1.45.2) (2026-06-16)


### Bug Fixes

* **prometheus_stack:** unsafe_writes on prometheus.yml for Docker bind-mount inode stability ([#474](https://github.com/dryvist/ansible-proxmox-apps/issues/474)) ([a39e9b1](https://github.com/dryvist/ansible-proxmox-apps/commit/a39e9b19dc59deaa673ae76171976c023c3c80e9))

## [1.45.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.45.0...v1.45.1) (2026-06-16)


### Bug Fixes

* **prometheus:** remote_write URL path + Splunk host from instance ([#471](https://github.com/dryvist/ansible-proxmox-apps/issues/471)) ([38bdf42](https://github.com/dryvist/ansible-proxmox-apps/commit/38bdf42f391735f5451b32ad382a9244fcd8ba49))

## [1.45.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.44.0...v1.45.0) (2026-06-16)


### Features

* **prometheus:** remote_write → Cribl Stream → Splunk netmon ([#469](https://github.com/dryvist/ansible-proxmox-apps/issues/469)) ([a7aef9f](https://github.com/dryvist/ansible-proxmox-apps/commit/a7aef9f37add48842e914ca310d7aa45160f0b8e))

## [1.44.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.43.0...v1.44.0) (2026-06-15)


### Features

* **wan_hop_discovery:** echo-validated dynamic ISP-hop discovery ([#463](https://github.com/dryvist/ansible-proxmox-apps/issues/463)) ([9968909](https://github.com/dryvist/ansible-proxmox-apps/commit/9968909db63526c565e091372d25012479d3b97f))

## [1.43.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.42.0...v1.43.0) (2026-06-15)


### Features

* **monitoring:** network_quality role (smokeping_prober) on the prometheus LXC ([#456](https://github.com/dryvist/ansible-proxmox-apps/issues/456)) ([036e9f2](https://github.com/dryvist/ansible-proxmox-apps/commit/036e9f21548e9409afd504c3dcc17bee7b2e3761))

## [1.42.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.41.1...v1.42.0) (2026-06-15)


### Features

* **object-storage:** add RustFS object_storage role replacing MinIO ([#455](https://github.com/dryvist/ansible-proxmox-apps/issues/455)) ([0831def](https://github.com/dryvist/ansible-proxmox-apps/commit/0831def422287dc6ec84206b6084ac465135b210))

## [1.41.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.41.0...v1.41.1) (2026-06-15)


### Bug Fixes

* **download_vpn:** wait for the LAN gateway before lanroute adds routes ([9975090](https://github.com/dryvist/ansible-proxmox-apps/commit/997509029b787ab62bfeb405201fef0f0b578d48))

## [1.41.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.40.1...v1.41.0) (2026-06-14)


### Features

* **technitium:** install bare-metal from our MinIO mirror, drop the dead vendor host ([a1e48a9](https://github.com/dryvist/ansible-proxmox-apps/commit/a1e48a9a2d097fde10242b3ba1b29a7bf5f0753c))

## [1.40.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.40.0...v1.40.1) (2026-06-14)


### Bug Fixes

* **inventory:** assign unifi_metrics_group from unifi_metrics tag ([#445](https://github.com/dryvist/ansible-proxmox-apps/issues/445)) ([1fe7b7f](https://github.com/dryvist/ansible-proxmox-apps/commit/1fe7b7f842b848d7631b1a197e5a7dc115e6c18e))

## [1.40.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.39.0...v1.40.0) (2026-06-14)


### Features

* **configarr:** enforce TRaSH quality profiles/custom formats via Configarr ([#447](https://github.com/dryvist/ansible-proxmox-apps/issues/447)) ([a5c5260](https://github.com/dryvist/ansible-proxmox-apps/commit/a5c5260c72e7b28766c45455130295c95aa1429e))

## [1.39.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.38.0...v1.39.0) (2026-06-14)


### Features

* **inventory:** derive each LXC ansible_host from its node, drop global PROXMOX_VE_HOSTNAME ([#443](https://github.com/dryvist/ansible-proxmox-apps/issues/443)) ([107ee3b](https://github.com/dryvist/ansible-proxmox-apps/commit/107ee3bca68b0de9e36e9ffa125a0e08c85af9b3))

## [1.38.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.37.0...v1.38.0) (2026-06-14)


### Features

* **plex:** self-claim by minting a claim token from PLEX_TOKEN ([#441](https://github.com/dryvist/ansible-proxmox-apps/issues/441)) ([6bbd392](https://github.com/dryvist/ansible-proxmox-apps/commit/6bbd3925888e0e540a84a0d8d80bc6af0879aff8))

## [1.37.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.36.1...v1.37.0) (2026-06-14)


### Features

* **service_deadman:** deadman watchdog for keystone SPOFs ([8815426](https://github.com/dryvist/ansible-proxmox-apps/commit/88154268f5893bdc5cbf1f7d94ccc44fce797b6d))

## [1.36.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.36.0...v1.36.1) (2026-06-14)


### Bug Fixes

* **syslog_forwarder:** start rsyslog in unprivileged LXC ([#433](https://github.com/dryvist/ansible-proxmox-apps/issues/433)) ([45b09e9](https://github.com/dryvist/ansible-proxmox-apps/commit/45b09e9c709bdcf46f340f796a830b0ecdac974a))

## [1.36.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.35.0...v1.36.0) (2026-06-14)


### Features

* **blackbox_exporter:** add WAN active-probe exporter role ([#430](https://github.com/dryvist/ansible-proxmox-apps/issues/430)) ([46cc2f7](https://github.com/dryvist/ansible-proxmox-apps/commit/46cc2f7d3c6a2955a9745d143dd7841e22b3a790))

## [1.35.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.34.5...v1.35.0) (2026-06-14)


### Features

* **unifi_metrics:** ship full UniFi controller telemetry to Splunk ([#425](https://github.com/dryvist/ansible-proxmox-apps/issues/425)) ([a180746](https://github.com/dryvist/ansible-proxmox-apps/commit/a1807469aef07f497752ebc3501a0377e5980369))

## [1.34.5](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.34.4...v1.34.5) (2026-06-14)


### Bug Fixes

* **schema:** accept FQDN in ingress ip field for DHCP-first guests ([#431](https://github.com/dryvist/ansible-proxmox-apps/issues/431)) ([44a31af](https://github.com/dryvist/ansible-proxmox-apps/commit/44a31af8d944692ce030694e57c57bb30dce4fd5))

## [1.34.4](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.34.3...v1.34.4) (2026-06-14)


### Bug Fixes

* **plex:** publish claimed server to plex.tv so clients can discover it ([#427](https://github.com/dryvist/ansible-proxmox-apps/issues/427)) ([307805a](https://github.com/dryvist/ansible-proxmox-apps/commit/307805a13329e781cbb1e07a9e753ecbd6767a5f))

## [1.34.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.34.2...v1.34.3) (2026-06-13)


### Bug Fixes

* **media:** self-own *arr keys, non-fatal seerr reg, secret preflights ([#422](https://github.com/dryvist/ansible-proxmox-apps/issues/422)) ([30802f0](https://github.com/dryvist/ansible-proxmox-apps/commit/30802f0e9da90ee719eb56630d352f4846efe46f))

## [1.34.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.34.1...v1.34.2) (2026-06-13)


### Bug Fixes

* **infra:** add restart-on-failure backoff to keystone LB services ([#421](https://github.com/dryvist/ansible-proxmox-apps/issues/421)) ([84c613c](https://github.com/dryvist/ansible-proxmox-apps/commit/84c613ca023118b474166261c4a428678e303d66))

## [1.34.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.34.0...v1.34.1) (2026-06-13)


### Bug Fixes

* **cribl_stream:** conditionally stamp Splunk metadata on the S2S input ([#417](https://github.com/dryvist/ansible-proxmox-apps/issues/417)) ([795d983](https://github.com/dryvist/ansible-proxmox-apps/commit/795d983614325048b3ef17ac0f34ffdc31c078d0))
* **inventory:** fail loud instead of silently using a stale cache ([#418](https://github.com/dryvist/ansible-proxmox-apps/issues/418)) ([b628045](https://github.com/dryvist/ansible-proxmox-apps/commit/b628045bde6d4de224b15fdcd5550c59b46cd3d2))

## [1.34.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.33.5...v1.34.0) (2026-06-13)


### Features

* **cribl:** route UniFi IPFIX/NetFlow to the netflow index ([#415](https://github.com/dryvist/ansible-proxmox-apps/issues/415)) ([b50f5e9](https://github.com/dryvist/ansible-proxmox-apps/commit/b50f5e9cce5253cb511ed9f3fae372aeac253268))

## [1.33.5](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.33.4...v1.33.5) (2026-06-12)


### Bug Fixes

* **media:** unprivileged-LXC /data access, DHCP-first addressing, Plex apt, servarr wiring ([#413](https://github.com/dryvist/ansible-proxmox-apps/issues/413)) ([6b64c8b](https://github.com/dryvist/ansible-proxmox-apps/commit/6b64c8ba46de7ccb0f0bbd114f7b08b9cc7ca4dd))

## [1.33.4](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.33.3...v1.33.4) (2026-06-12)


### Bug Fixes

* **media:** run VPN downloader last so it can't block the stack ([7ba5f0b](https://github.com/dryvist/ansible-proxmox-apps/commit/7ba5f0b209788e50d97b693370230a4047456fcd))

## [1.33.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.33.2...v1.33.3) (2026-06-12)


### Bug Fixes

* **cribl_stream:** S2S input must be tcpjson — cribl_tcp is distributed-only ([#408](https://github.com/dryvist/ansible-proxmox-apps/issues/408)) ([3443160](https://github.com/dryvist/ansible-proxmox-apps/commit/34431602589a8d9ddf3002bc89ab97090eceb917))

## [1.33.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.33.1...v1.33.2) (2026-06-12)


### Bug Fixes

* **technitium_dns:** point dhcp-first guest A records at reserved_ip ([#401](https://github.com/dryvist/ansible-proxmox-apps/issues/401)) ([f840552](https://github.com/dryvist/ansible-proxmox-apps/commit/f840552f551ba23ea5cc5f355baad1b554b2aefd))

## [1.33.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.33.0...v1.33.1) (2026-06-12)


### Bug Fixes

* **tests:** add cribl_s2s to the template-render fixture service_ports ([#406](https://github.com/dryvist/ansible-proxmox-apps/issues/406)) ([1054499](https://github.com/dryvist/ansible-proxmox-apps/commit/1054499c4aba583c8e720d115ff0aa6f8e6f9206))

## [1.33.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.32.1...v1.33.0) (2026-06-12)


### Features

* **media:** cut media stack over to unified /data hardlink layout + resilience ([#400](https://github.com/dryvist/ansible-proxmox-apps/issues/400)) ([4f4cf3b](https://github.com/dryvist/ansible-proxmox-apps/commit/4f4cf3bb1d005dedc31c3db53e6509fb7ff4598c))

## [1.32.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.32.0...v1.32.1) (2026-06-12)


### Bug Fixes

* **cribl:** idempotent converge — guard mode-edge, drift-check stream outputs ([#402](https://github.com/dryvist/ansible-proxmox-apps/issues/402)) ([91df14f](https://github.com/dryvist/ansible-proxmox-apps/commit/91df14fe32238d42548a255ce84ec0974d84efce))

## [1.32.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.31.0...v1.32.0) (2026-06-12)


### Features

* **inventory:** accept DHCP-first container fields (mac, reserved_ip, FQDN ip) ([#399](https://github.com/dryvist/ansible-proxmox-apps/issues/399)) ([1b0ef9f](https://github.com/dryvist/ansible-proxmox-apps/commit/1b0ef9f06c48421fe70d56e101441ddbeac893f7))

## [1.31.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.30.0...v1.31.0) (2026-06-12)


### Features

* **cribl:** S2S path — HAProxy :10300 frontend + Stream cribl_tcp input ([#393](https://github.com/dryvist/ansible-proxmox-apps/issues/393)) ([2607e2e](https://github.com/dryvist/ansible-proxmox-apps/commit/2607e2e0b9984360ea5b9c39df019994bb7eec0f))
* **inventory:** resolve inventory S3-first via amazon.aws (drop sync script) ([#397](https://github.com/dryvist/ansible-proxmox-apps/issues/397)) ([6e2688f](https://github.com/dryvist/ansible-proxmox-apps/commit/6e2688fa1e1c6e3b8b1186de946aaa188267b2f4))


### Bug Fixes

* **e2e:** search srcPort (Cribl netflow field name); unshadow inventory_path ([#395](https://github.com/dryvist/ansible-proxmox-apps/issues/395)) ([5150cf9](https://github.com/dryvist/ansible-proxmox-apps/commit/5150cf900a379503bb27a3c891c2f96f308ca89d))
* **inventory:** scrub manual terragrunt-output instructions from fail messages ([#398](https://github.com/dryvist/ansible-proxmox-apps/issues/398)) ([227dafa](https://github.com/dryvist/ansible-proxmox-apps/commit/227dafae6fc9c707b2b507bac0d6840b63f1a9fa))

## [1.30.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.29.3...v1.30.0) (2026-06-11)


### Features

* **pipeline:** consume syslog_port_map as single source of truth + FQDN Splunk host ([#390](https://github.com/dryvist/ansible-proxmox-apps/issues/390)) ([ec835af](https://github.com/dryvist/ansible-proxmox-apps/commit/ec835af6e7f73a54e3bccc97996c37959acb1be7))

## [1.29.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.29.2...v1.29.3) (2026-06-11)


### Bug Fixes

* **e2e:** repair validation harness — check mode, Edge paths, per-edge tests, loud gate ([#388](https://github.com/dryvist/ansible-proxmox-apps/issues/388)) ([673d20d](https://github.com/dryvist/ansible-proxmox-apps/commit/673d20dc4b5c09c8b8a2ed6ae9d064b4706b37c7))

## [1.29.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.29.1...v1.29.2) (2026-06-11)


### Bug Fixes

* **netmon:** make molecule pass + fix Starlink exporter image/flags ([#386](https://github.com/dryvist/ansible-proxmox-apps/issues/386)) ([a91086f](https://github.com/dryvist/ansible-proxmox-apps/commit/a91086fc2d4c71600b33c2b113cda26e2bf8a366))

## [1.29.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.29.0...v1.29.1) (2026-06-10)


### Bug Fixes

* **ci:** accept apex ingress entries in schema + wrap long test lines ([#385](https://github.com/dryvist/ansible-proxmox-apps/issues/385)) ([9e7bb38](https://github.com/dryvist/ansible-proxmox-apps/commit/9e7bb3896190675d87a82d4200f72256e36965a1))

## [1.29.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.28.0...v1.29.0) (2026-06-10)


### Features

* **netmon:** per-WAN Telegraf collection into the Splunk netmon index ([#383](https://github.com/dryvist/ansible-proxmox-apps/issues/383)) ([d4ec0f6](https://github.com/dryvist/ansible-proxmox-apps/commit/d4ec0f61a339f755088ab59831ade370c3815f51))

## [1.28.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.27.0...v1.28.0) (2026-06-09)


### Features

* **syslog_forwarder:** forward infra LXC logs to the Cribl pipeline ([#377](https://github.com/dryvist/ansible-proxmox-apps/issues/377)) ([5ba4e7c](https://github.com/dryvist/ansible-proxmox-apps/commit/5ba4e7c97750db63c4356b0cf08b5ce9d4097056))

## [1.27.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.26.6...v1.27.0) (2026-06-09)


### Features

* **traefik+technitium:** front Proxmox cluster UI at the subdomain apex ([#376](https://github.com/dryvist/ansible-proxmox-apps/issues/376)) ([ee2d23b](https://github.com/dryvist/ansible-proxmox-apps/commit/ee2d23b95cef7117857612ea6f03787ca0e6fe33))

## [1.26.6](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.26.5...v1.26.6) (2026-06-07)


### Bug Fixes

* **download_vpn:** re-assert lanroute table before deploy-time gate ([#371](https://github.com/dryvist/ansible-proxmox-apps/issues/371)) ([93d4981](https://github.com/dryvist/ansible-proxmox-apps/commit/93d498154819845ede340e92105247c7cfc40b48)), closes [#367](https://github.com/dryvist/ansible-proxmox-apps/issues/367)

## [1.26.5](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.26.4...v1.26.5) (2026-06-07)


### Bug Fixes

* **ntp+servarr_wiring:** reliable LXC detection and Sonarr v4 quality profile ([a12173e](https://github.com/dryvist/ansible-proxmox-apps/commit/a12173e97bc4bd52ed15a4119cbce7d6a244795f))

## [1.26.4](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.26.3...v1.26.4) (2026-06-07)


### Bug Fixes

* **ntp:** skip chrony service start in LXC; exclude download_vpn from apt proxy ([#366](https://github.com/dryvist/ansible-proxmox-apps/issues/366)) ([ddb411f](https://github.com/dryvist/ansible-proxmox-apps/commit/ddb411f2b30fc8f2823e845b465e4d01ae38755c))

## [1.26.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.26.2...v1.26.3) (2026-06-07)


### Bug Fixes

* **download_vpn:** skip apt cache refresh when the proxy is unreachable ([#364](https://github.com/dryvist/ansible-proxmox-apps/issues/364)) ([1909b3e](https://github.com/dryvist/ansible-proxmox-apps/commit/1909b3e50610c3b3a3967f237acc7a1dacfe0100)), closes [#363](https://github.com/dryvist/ansible-proxmox-apps/issues/363)

## [1.26.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.26.1...v1.26.2) (2026-06-07)


### Bug Fixes

* **download_vpn:** set qBittorrent auth whitelist via API, not template ([#361](https://github.com/dryvist/ansible-proxmox-apps/issues/361)) ([e6122d8](https://github.com/dryvist/ansible-proxmox-apps/commit/e6122d8e8babdb4096bba2f9190eb7b604e717c4)), closes [#355](https://github.com/dryvist/ansible-proxmox-apps/issues/355)

## [1.26.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.26.0...v1.26.1) (2026-06-07)


### Bug Fixes

* **download_vpn:** correct qBittorrent uTP/overhead rate-limit API field names ([#359](https://github.com/dryvist/ansible-proxmox-apps/issues/359)) ([1a56300](https://github.com/dryvist/ansible-proxmox-apps/commit/1a563004d6b34a91b214e5706e45a66702706869))

## [1.26.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.25.1...v1.26.0) (2026-06-07)


### Features

* **download_vpn:** API-driven bandwidth QoS + fail-closed LAN-reply routing ([#356](https://github.com/dryvist/ansible-proxmox-apps/issues/356)) ([3eabbc0](https://github.com/dryvist/ansible-proxmox-apps/commit/3eabbc00c043a12c36c3cbb2946b49a81e421a64))

## [1.25.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.25.0...v1.25.1) (2026-06-07)


### Bug Fixes

* **download_vpn:** tighten qBittorrent rate limits, schedule, and seeding ([#354](https://github.com/dryvist/ansible-proxmox-apps/issues/354)) ([4e28939](https://github.com/dryvist/ansible-proxmox-apps/commit/4e289395ef2b04be313b5d920e0dff2a11d1975b))

## [1.25.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.24.0...v1.25.0) (2026-06-06)


### Features

* **download_vpn:** skip qBittorrent WebUI auth for trusted subnets ([#352](https://github.com/dryvist/ansible-proxmox-apps/issues/352)) ([70b50d9](https://github.com/dryvist/ansible-proxmox-apps/commit/70b50d9ef98a68199ac15ce41358cd153bb10826))

## [1.24.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.23.0...v1.24.0) (2026-06-06)


### Features

* **download_vpn:** policy-route LAN web-UI replies for cross-subnet access ([#350](https://github.com/dryvist/ansible-proxmox-apps/issues/350)) ([4413289](https://github.com/dryvist/ansible-proxmox-apps/commit/4413289169daa0e39ac3dde79843838b3b14d47e))

## [1.23.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.22.1...v1.23.0) (2026-06-05)


### Features

* **openbao:** add OpenBao secrets-manager role (Raft node 1) ([f92ab0a](https://github.com/dryvist/ansible-proxmox-apps/commit/f92ab0a29272d548e517ae64d570682570ba8d54))

## [1.22.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.22.0...v1.22.1) (2026-06-04)


### Bug Fixes

* **technitium_dns:** authenticate per node for HA secondaries ([#346](https://github.com/dryvist/ansible-proxmox-apps/issues/346)) ([d5fcbd2](https://github.com/dryvist/ansible-proxmox-apps/commit/d5fcbd26f14fbb70ac3627ccd905213043d2e808))

## [1.22.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.21.0...v1.22.0) (2026-06-04)


### Features

* **immich:** self-hosted photo/video backup (Docker-in-LXC) ([#344](https://github.com/dryvist/ansible-proxmox-apps/issues/344)) ([9ea5216](https://github.com/dryvist/ansible-proxmox-apps/commit/9ea5216e31ebb9887d211bf04ecfcaedc1b59db8))

## [1.21.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.20.2...v1.21.0) (2026-06-04)


### Features

* **media:** bake torrent etiquette defaults — ratio/seed/anon-off/removeCompleted ([#327](https://github.com/dryvist/ansible-proxmox-apps/issues/327)) ([edd63f5](https://github.com/dryvist/ansible-proxmox-apps/commit/edd63f5a66aea2c7f1e7883a0904f297fa0fb77b))

## [1.20.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.20.1...v1.20.2) (2026-06-04)


### Bug Fixes

* **open_webui:** install sudo for become_user privilege drop ([b245e5a](https://github.com/dryvist/ansible-proxmox-apps/commit/b245e5a0f1614bcb6c592ee23e215d48931f2716))

## [1.20.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.20.0...v1.20.1) (2026-06-04)


### Bug Fixes

* **open_webui:** install curl/ca-certificates before uv installer ([61d7cc1](https://github.com/dryvist/ansible-proxmox-apps/commit/61d7cc131b5771ff036341526f066ffb889c1241))

## [1.20.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.19.4...v1.20.0) (2026-06-04)


### Features

* **traefik:** support HTTPS backends with self-signed certs ([#337](https://github.com/dryvist/ansible-proxmox-apps/issues/337)) ([57fa095](https://github.com/dryvist/ansible-proxmox-apps/commit/57fa095937e26fe17f30682ae321b0cf2176f3c5))

## [1.19.4](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.19.3...v1.19.4) (2026-06-04)


### Bug Fixes

* **ollama:** create systemd drop-in dir before env override ([5f2e453](https://github.com/dryvist/ansible-proxmox-apps/commit/5f2e4530634adbb8867335418eddef0008f9c029))

## [1.19.3](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.19.2...v1.19.3) (2026-06-04)


### Bug Fixes

* **ollama:** join GPU device-owning groups by runtime stat, not fixed GIDs ([94da2cf](https://github.com/dryvist/ansible-proxmox-apps/commit/94da2cfe6ee4e737c5d36b900d3749e743f9182c))

## [1.19.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.19.1...v1.19.2) (2026-06-04)


### Bug Fixes

* **ollama:** install curl/ca-certificates/zstd before Ollama install ([ecb4602](https://github.com/dryvist/ansible-proxmox-apps/commit/ecb46029ed79221d379176e39e45c1939cf80acd))

## [1.19.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.19.0...v1.19.1) (2026-06-04)


### Bug Fixes

* **inventory-schema:** make port registries extensible ([#326](https://github.com/dryvist/ansible-proxmox-apps/issues/326)) ([8bf0b39](https://github.com/dryvist/ansible-proxmox-apps/commit/8bf0b39bbd3a7f10d1fc8053f08d94f0f576d189))

## [1.19.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.18.0...v1.19.0) (2026-06-04)


### Features

* local Hermes LLM — ollama + open_webui roles ([7c90dc3](https://github.com/dryvist/ansible-proxmox-apps/commit/7c90dc3c4ac06dfb1026b9cd04d3c50ed22198e0))

## [1.18.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.17.1...v1.18.0) (2026-06-03)


### Features

* **technitium_dns:** native primary/secondary HA mode ([#319](https://github.com/dryvist/ansible-proxmox-apps/issues/319)) ([d38bd65](https://github.com/dryvist/ansible-proxmox-apps/commit/d38bd651035f7f44a683edc8c86761bce96beb26))

## [1.17.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.17.0...v1.17.1) (2026-06-03)


### Bug Fixes

* **traefik:** unprivileged-LXC systemd + HTTPS redirect + PROXMOX_SUBDOMAIN ingress base ([#316](https://github.com/dryvist/ansible-proxmox-apps/issues/316)) ([f33c73b](https://github.com/dryvist/ansible-proxmox-apps/commit/f33c73b29ced8cf50d7a10bd36e8e81050fd57be))

## [1.17.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.16.0...v1.17.0) (2026-06-03)


### Features

* **traefik:** HTTPS ingress for all service UIs via wildcard ACME ([58064c9](https://github.com/dryvist/ansible-proxmox-apps/commit/58064c9db1dba2cd4915fc42b6d09ef50e344182)), closes [#247](https://github.com/dryvist/ansible-proxmox-apps/issues/247)

## [1.16.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.15.0...v1.16.0) (2026-06-03)


### Features

* **media:** add validate-media playbook for indexer health and sync ([#311](https://github.com/dryvist/ansible-proxmox-apps/issues/311)) ([7b1809e](https://github.com/dryvist/ansible-proxmox-apps/commit/7b1809e7e0cd2e405e75f37a916d47bceb060639))

## [1.15.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.14.2...v1.15.0) (2026-06-03)


### Features

* **media:** migrate request app from deprecated Jellyseerr to Seerr ([#307](https://github.com/dryvist/ansible-proxmox-apps/issues/307)) ([4e03af1](https://github.com/dryvist/ansible-proxmox-apps/commit/4e03af1ddd4fdda959927a2fb8ec4209c5f72b41))
* **media:** split movies and shows into separate ZFS datasets ([#306](https://github.com/dryvist/ansible-proxmox-apps/issues/306)) ([8601008](https://github.com/dryvist/ansible-proxmox-apps/commit/86010086a37e079cd2e83504e939eba4e8eafc1b))


### Bug Fixes

* **jellyseerr:** complete owner + service registration automatically ([#304](https://github.com/dryvist/ansible-proxmox-apps/issues/304)) ([ea4aa53](https://github.com/dryvist/ansible-proxmox-apps/commit/ea4aa536daa24dc9c12b4a58fa84852a107bd299))
* **media:** reconcile Seerr Sonarr/Radarr root folder on drift ([#310](https://github.com/dryvist/ansible-proxmox-apps/issues/310)) ([3cc3b59](https://github.com/dryvist/ansible-proxmox-apps/commit/3cc3b59e2d5a181bb37e18e6c9504fdceae919fa))
* **servarr:** set a valid auth method so the UI isn't walled off ([#305](https://github.com/dryvist/ansible-proxmox-apps/issues/305)) ([5798012](https://github.com/dryvist/ansible-proxmox-apps/commit/57980120b694ba69b68435a14336750c553c5cae))

## [1.14.2](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.14.1...v1.14.2) (2026-06-02)


### Bug Fixes

* **media:** unblock downloads and complete last-mile media wiring ([#302](https://github.com/dryvist/ansible-proxmox-apps/issues/302)) ([b8da36a](https://github.com/dryvist/ansible-proxmox-apps/commit/b8da36a54168a04ffa6d70fdb7187f0b606603aa))

## [1.14.1](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.14.0...v1.14.1) (2026-06-01)


### Bug Fixes

* **download_vpn:** use wg-quick auto routing — drop recursive Table=off design ([#298](https://github.com/dryvist/ansible-proxmox-apps/issues/298)) ([a069b77](https://github.com/dryvist/ansible-proxmox-apps/commit/a069b778fd4c5f848bec9247596a18ea408293d8))
* **media:** self-healing Jellyseerr wiring + idempotent non-fatal Plex claim ([#301](https://github.com/dryvist/ansible-proxmox-apps/issues/301)) ([120bae7](https://github.com/dryvist/ansible-proxmox-apps/commit/120bae74641c94492701f03409af2ec7ef4b6b4f))

## [1.14.0](https://github.com/dryvist/ansible-proxmox-apps/compare/v1.13.0...v1.14.0) (2026-06-01)


### Features

* **download_vpn:** VPN-locked qBittorrent+Prowlarr LXC with fail-closed killswitch ([#286](https://github.com/dryvist/ansible-proxmox-apps/issues/286)) ([58cc4f3](https://github.com/dryvist/ansible-proxmox-apps/commit/58cc4f30d14cc0221621390cd37826abea1fafbe))
* **idrac_kvm_docker:** rebuild viewer image with AVCT client; LXC wiring + ports 5410/5710 ([#284](https://github.com/dryvist/ansible-proxmox-apps/issues/284)) ([e528aa5](https://github.com/dryvist/ansible-proxmox-apps/commit/e528aa56a1e5537faa55d3b03481ac50351691fd))
* **media:** add deterministic servarr API keys to SOPS for self-wiring ([#290](https://github.com/dryvist/ansible-proxmox-apps/issues/290)) ([963eced](https://github.com/dryvist/ansible-proxmox-apps/commit/963eced4a0e037045dde30a16d442fdc08c11344))
* **media:** jellyseerr role + idempotent Servarr-API self-wiring ([#289](https://github.com/dryvist/ansible-proxmox-apps/issues/289)) ([af2b707](https://github.com/dryvist/ansible-proxmox-apps/commit/af2b7079cda6cd4d618a12360e0b2575f7eb2429))
* **plex:** switch to Plex v2 apt repo (ed25519) for Debian 13 ([#297](https://github.com/dryvist/ansible-proxmox-apps/issues/297)) ([0d0f202](https://github.com/dryvist/ansible-proxmox-apps/commit/0d0f202175ee6a6707918a56134711d00b4617d3))
* **zot_registry:** self-hosted Zot registry + docker mirror client config ([#287](https://github.com/dryvist/ansible-proxmox-apps/issues/287)) ([dffd5a5](https://github.com/dryvist/ansible-proxmox-apps/commit/dffd5a5097e9e75a3d4e58738cfa4745415e32c8))


### Bug Fixes

* **ci:** repoint release-please caller to org-native reusable workflow ([#292](https://github.com/dryvist/ansible-proxmox-apps/issues/292)) ([aecf5e4](https://github.com/dryvist/ansible-proxmox-apps/commit/aecf5e4581b04be40f85ec129602b7bae1aed30a))
* **download_vpn:** add openresolv so wg-quick DNS= directive works on Debian 13 LXC ([#293](https://github.com/dryvist/ansible-proxmox-apps/issues/293)) ([f05532b](https://github.com/dryvist/ansible-proxmox-apps/commit/f05532b6b066ec85734b63488580618b44033755))

## [1.13.0](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.12.1...v1.13.0) (2026-05-25)


### Features

* **infisical:** add infisical_docker role + group_vars + tests ([#277](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/277)) ([a87e579](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/a87e579145d6273782ec5787ea3728bd9c8c134f))

## [1.12.1](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.12.0...v1.12.1) (2026-05-25)


### Bug Fixes

* **deps:** refresh gh-aw action SHA pins [aw:gh-aw-pin-refresh] ([#278](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/278)) ([110058d](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/110058d08ce4713db7e5d0e7098e87c0dd70fcd8))

## [1.12.0](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.11.0...v1.12.0) (2026-05-24)


### Features

* **healthchecks:** self-hosted deadman receiver LXC role ([#275](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/275)) ([f506b03](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/f506b0334bd87d0750a2416164c7e9ad1a08078a))

## [1.11.0](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.10.0...v1.11.0) (2026-05-24)


### Features

* **e2e:** add macOS Cribl Edge -&gt; Splunk freshness gate ([80926fb](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/80926fb2bed16c89a90e93cfaac628d1d7c2cf3a))

## [1.10.0](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.9.4...v1.10.0) (2026-05-24)


### Features

* **haproxy:** add opt-in HTTP/HTTPS reverse proxy frontends ([1cbd09b](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/1cbd09b7b83b3646ad5e0a7c997f891dbd651de7))

## [1.9.4](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.9.3...v1.9.4) (2026-05-24)


### Bug Fixes

* **pre-commit:** exclude release-please CHANGELOG.md from markdownlint ([#266](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/266)) ([ad8b71c](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/ad8b71c5462705cbd38e2e7807da1ed401e3eb5b))

## [1.9.3](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.9.2...v1.9.3) (2026-05-22)


### Bug Fixes

* **tests:** roll Cribl fixture image to :latest ([#260](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/260)) ([6dbf6d7](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/6dbf6d7203530ef04b603817975278c79aa50919))

## [1.9.2](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.9.1...v1.9.2) (2026-05-21)


### Bug Fixes

* **deps:** refresh gh-aw action SHA pins ([#262](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/262)) ([e15de38](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/e15de38c006b8bbd1b289a8959fc19e23e51ae22))

## [1.9.1](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.9.0...v1.9.1) (2026-05-18)


### Bug Fixes

* **deps:** refresh gh-aw action SHA pins ([#258](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/258)) ([afbd69d](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/afbd69d59c6456e600a21886a7c77af9b974ada9))

## [1.9.0](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.8.0...v1.9.0) (2026-05-16)


### Features

* **idrac_kvm_docker:** add HTML5 iDRAC KVM role with ipmitool fallback ([#256](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/256)) ([ecf2390](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/ecf23908492378c2a323dc81919fce7554a988bd))

## [1.8.0](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.7.1...v1.8.0) (2026-05-15)


### Features

* **ntp:** vendor ntp role and add client baseline ([#253](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/253)) ([27264e4](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/27264e4a742218bd5aabc4daf78316fe6dc09437)), closes [#243](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/243)

## [1.7.1](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.7.0...v1.7.1) (2026-05-15)


### Bug Fixes

* **deps:** refresh gh-aw action SHA pins ([#251](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/251)) ([d89e82d](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/d89e82ddb98215aa125bdc59559f202d549bcb16))

## [1.7.0](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.6.2...v1.7.0) (2026-05-13)


### Features

* **openproject:** add OpenProject CE Docker-in-LXC role ([#244](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/244)) ([b370e76](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/b370e765ab7f47732d38a1ef338ad208e8326238))

## [1.6.2](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.6.1...v1.6.2) (2026-05-11)


### Bug Fixes

* **deps:** refresh gh-aw action SHA pins ([#240](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/240)) ([db96357](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/db96357f6089ccf75089020ff525e565f72c7222))

## [1.6.1](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.6.0...v1.6.1) (2026-05-08)

### Bug Fixes

* **deps:** refresh gh-aw action SHA pins ([319b1e4](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/319b1e493d4a47dd85e42b2a2fdc3a3f22f69f34))

## [1.6.0](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.5.11...v1.6.0) (2026-05-07)

### Features

* **cribl_packs:** deploy orphan Cribl packs and add E2E schedule ([#228](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/228)) ([dc2be6c](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/dc2be6cab5337a7afb08ecde03e28e4898fa2ec6))

## [1.5.11](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.5.10...v1.5.11) (2026-05-04)

### Bug Fixes

* **deps:** refresh gh-aw action SHA pins ([#233](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/233)) ([1e422f7](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/1e422f710e96ea288870ce8826e9890b94c91b28))

## [1.5.10](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.5.9...v1.5.10) (2026-05-03)

### Bug Fixes

* **ci:** remove deprecated app-id secret passthrough ([8b22c0a](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/8b22c0a194fc1497d865006ef5a2932404a9b078))

## [1.5.9](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.5.8...v1.5.9) (2026-05-03)

### Bug Fixes

* **deps:** refresh gh-aw action SHA pins ([#229](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/229)) ([9f2c8f9](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/9f2c8f980a99c25d075689490e67e6b49edd297c))

## [1.5.8](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.5.7...v1.5.8) (2026-04-29)

### Bug Fixes

* **deps:** refresh gh-aw action SHA pins ([#226](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/226)) ([6c27210](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/6c2721066f0977babd758ddfb97ed58e22f965c8))

## [1.5.7](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.5.6...v1.5.7) (2026-04-26)

### Bug Fixes

* **deps:** refresh gh-aw action SHA pins ([a8d4b79](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/a8d4b79080495d4e880aa410777da85e1aa2801b))

## [1.5.6](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.5.5...v1.5.6) (2026-04-24)

### Bug Fixes

* **deps:** refresh gh-aw action SHA pins ([#218](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/218)) ([4f2a598](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/4f2a5986fc134fbf6e173ba93da67c12c1b9b931))

## [1.5.5](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.5.4...v1.5.5) (2026-04-21)

### Bug Fixes

* **ci:** add gh-aw-pin-refresh workflow and recompile lock files ([3a77fdf](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/3a77fdf5a5e6ab7800e5b5e4da7a5511084adedf))

## [1.5.4](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.5.3...v1.5.4) (2026-04-13)

### Bug Fixes

* add automation bots to AI Moderator skip-bots ([#208](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/208)) ([802af38](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/802af38c30c775fc9678e002572a3caae7aa83bb))

## [1.5.3](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.5.2...v1.5.3) (2026-04-13)

### Bug Fixes

* **gh-aw:** recompile agentic workflow lock files with v0.68.1 ([d8fcfbd](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/d8fcfbd3fe150b3a5cfaa2d02c63017a4df5bacc))

## [1.5.2](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.5.1...v1.5.2) (2026-04-12)

### Bug Fixes

* **cribl_edge:** deploy all config to local/edge instead of local/cribl ([#191](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/191)) ([cb0fdc4](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/cb0fdc4806e3f5af438e06c24eb2938f5fa2317b))

## [1.5.1](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.5.0...v1.5.1) (2026-04-12)

### Bug Fixes

* **cribl_edge:** correct inputs.yml key format to plain ID ([d4fbfba](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/d4fbfbab89a41bcf571766d569794547dbb26b28))

## [1.5.0](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.4.3...v1.5.0) (2026-04-12)

### Bug Fixes

* **validate:** check cribl-edge.service not cribl.service ([#181](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/181)) ([9e3d6b7](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/9e3d6b7e992bf8d894e0916d25ab0ddc719071a4))

## [1.4.3](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.4.2...v1.4.3) (2026-04-12)

### Bug Fixes

* **mssql_docker:** set data dir owner to UID 10001 for SQL Server ([#178](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/178)) ([f948617](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/f948617a59910714e939d4d8359bb0c26700694a))

## [1.4.2](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.4.1...v1.4.2) (2026-04-12)

### Bug Fixes

* **apt_cacher_ng:** append :443$ to PassThroughPattern for CONNECT match ([#176](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/176)) ([b4c0b69](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/b4c0b693b3eadeb735c62719511290bfa503a0cd))

## [1.4.1](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.4.0...v1.4.1) (2026-04-11)

### Bug Fixes

* **cribl_edge:** correct systemd service name cribl → cribl-edge ([#175](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/175)) ([77917ac](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/77917acdb037877357bc9c333a1a86a66791a009))
* **cribl:** install sudo so become_user: cribl actually works ([#173](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/173)) ([eb63022](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/eb630223b33ab053dcf476f6c3bb96e26236f586))

## [1.4.0](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.3.2...v1.4.0) (2026-04-11)

### Features

* **minio:** mirror infra artifacts into local bucket for offline hosts ([#171](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/171)) ([47bfbfe](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/47bfbfe384f805fdff0ee2e03b0565a4be3170f9))

## [1.3.2](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.3.1...v1.3.2) (2026-04-11)

### Bug Fixes

* **technitium_dns:** override ansible_become + fix Build A records loop ([#170](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/170)) ([a826633](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/a8266330d1fa4cb139f54db184f330c38411e880))
* **technitium:** use ?token= query param instead of X-Api-Token header ([#168](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/168)) ([2fa92c1](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/2fa92c1ea813fdd1a03b87bf060dd41e7d0d82dd))

## [1.3.1](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.3.0...v1.3.1) (2026-04-11)

### Bug Fixes

* **technitium_install:** correct API params for changePassword + createToken ([#166](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/166)) ([fde2fc9](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/fde2fc9954260e121b057416b3cc84832e4a14c2))

## [1.3.0](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.2.1...v1.3.0) (2026-04-11)

### Features

* **minio:** add validation checks and 10-year noncurrent lifecycle policy ([#163](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/163)) ([a1106c2](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/a1106c2249037351f6d79107b76fed8afd974234))

## [1.2.1](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.2.0...v1.2.1) (2026-04-11)

### Bug Fixes

* apt-cacher-ng startup + minio restricted-outbound deployment ([#161](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/161)) ([60d6811](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/60d6811029a8014f4d5d415b18217bc64207ee96))

## [1.2.0](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.1.7...v1.2.0) (2026-04-07)

### Features

* add MinIO role for artifact storage ([#158](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/158)) ([15338f2](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/15338f2f1a50d9da00883bc51d02784367854119))

## [1.1.7](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.1.6...v1.1.7) (2026-04-06)

### Bug Fixes

* resolve E2E deployment blockers ([#153](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/153)) ([f83f333](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/f83f33390f915554e45592950af505986376703b))

## [1.1.6](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.1.5...v1.1.6) (2026-04-04)

### Bug Fixes

* remove claude-review workflow — replaced by Gemini + Copilot ([#154](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/154)) ([a9db8d2](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/a9db8d221f0bde14cb7cc7355ca846492e111f54))

## [1.1.5](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.1.4...v1.1.5) (2026-04-02)

### Bug Fixes

* SHA-pin dopplerhq/secrets-fetch-action ([#151](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/151)) ([667187d](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/667187d6b712e2c3156def3495e89132cd06ed06))

## [1.1.4](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.1.3...v1.1.4) (2026-03-30)

### Bug Fixes

* use nix-devenv ansible-apps shell instead of local flake.nix ([#148](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/148)) ([5c42908](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/5c42908737aa0471578ac273d03fc7fe14b0c52d))

## [1.1.3](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.1.2...v1.1.3) (2026-03-26)

### Bug Fixes

* add systemd restart policies via shared role ([#146](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/146)) ([e45fd0e](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/e45fd0e01b203646f2332ab37c157b88cc5ddc78))

## [1.1.2](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.1.1...v1.1.2) (2026-03-25)

### Bug Fixes

* replace uv run with bare commands for Nix dev shell ([#142](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/142)) ([8786839](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/87868399bc4fdff3e14d4090eb4e5dd79d950204))

## [1.1.1](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.1.0...v1.1.1) (2026-03-25)

### Bug Fixes

* correct FQCN and add missing cribl-stream-02 to static inventory ([#141](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/141)) ([24c9cf1](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/24c9cf1f10f8131319668c44663b2025cf304e01))

## [1.1.0](https://github.com/JacobPEvans/ansible-proxmox-apps/compare/v1.0.0...v1.1.0) (2026-03-19)

### Features

* add Qdrant vector DB and LlamaIndex RAG with Molecule tests ([#127](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/127)) ([eb34db0](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/eb34db004ec39ccd02e8b03a23f83e527171fb30))
* add self-hosted GitHub Actions runners on docker-host VM ([#123](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/123)) ([9ff3a30](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/9ff3a308e6b5bb58979fd5e9864138a55e4559b2))
* **ci:** integrate Doppler secrets-fetch-action for molecule tests ([#134](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/134)) ([a0a8578](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/a0a8578165424ab478b5a55dbed04b4bfb52e1a2))
* fix UniFi syslog pipeline and add E2E testing ([03d633d](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/03d633d8d93c712a9f743c4996abe26c78b35ba8))
* **github_runner:** multi-repo support with admin PAT ([#128](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/128)) ([d4fb7f1](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/d4fb7f199353de2cb3af6adea0ba3873faee17c7))
* move IPFIX to Cribl Stream and upgrade to latest image ([12641cc](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/12641cc7280f1dedcb87923fb7a558982e339f9c))
* replace Docker Swarm pipeline with native LXC Cribl deployment ([93cb2c5](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/93cb2c507d7b426189112bd0f3aed145396585f3))

### Bug Fixes

* add missing cribl_docker_stack_hec_tls_verify to template test ([f8d5fe8](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/f8d5fe87c96bbef2e30920aa810266b3b24f4553))
* address code review findings across E2E pipeline ([2e27422](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/2e27422a7d671083176d114c5b36f01cede75e9e))
* address PR review feedback (security, validation, cleanup) ([f93aeb1](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/f93aeb121ba23f328a13d392b863e89842353dbe))
* address review feedback and fix template rendering tests ([5c5240d](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/5c5240d8c5ec1013bd5ccfde513bcebda3500361))
* align E2E test fixtures with inventory tag predicates and constants ([360d872](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/360d872f7ccde38370d4be956fa8b9bd828b9985))
* **ci:** add pull-requests: write for release-please auto-approval ([#124](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/124)) ([694cbe4](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/694cbe446eba14f1e6d678d588d981c58b226722))
* **ci:** gate E2E tests on runner availability variable ([#131](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/131)) ([e1f6e4d](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/e1f6e4d0130ec7d485635e061187b6b228f85871))
* **ci:** implement Merge Gatekeeper pattern with ci-gate.yml ([#115](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/115)) ([dad325a](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/dad325a7e0b2fbdfb36ead969439d5a029b88136))
* **ci:** restore Merge Gatekeeper pattern and fix E2E workflow ([3957454](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/3957454eb97e7de6e87d6eb7f69efcfaafeb291b))
* **ci:** use GitHub App token for release-please to trigger CI Gate ([#112](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/112)) ([56cca89](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/56cca89016765aa570c030367045873a6b7fcaed))
* complete E2E fixture alignment with inventory predicates and constants ([a4d1517](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/a4d15174299797bb5354286429482a8b7ebd8972))
* correct cribl_edge inventory group name in documentation ([642c485](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/642c485cfd8f374f3069bd9cab3fadbf5a646ff9))
* grant contents: write for release-please workflow ([d42a540](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/d42a540d7cbc95e5cf26a71218eeea30490d57b8))
* improve service validation and UDP port checks in pipeline playbook ([6735ca3](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/6735ca396f464197f3043b674117774392a20d39))
* **inventory:** add dedicated SSH key for Docker VM access ([#130](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/130)) ([9ec350b](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/9ec350be00cad2e8e9f705d7378cda5bee01f6cd))
* migrate release-please config to packages format ([4342b7a](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/4342b7a2cc805541f3195ad385dd70b3667b0adf))
* replace 10.0.1.x IPs with 192.168.0.x in test fixtures ([4a637a7](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/4a637a73995f166b9bea8dbcc1089b1953836073))
* replace Docker Swarm references with LXC-native Cribl targets ([6b9111a](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/6b9111adfb2a30f5b14e97bac375f9e06f80de1c))
* resolve 13 deployment bugs preventing pipeline from functioning ([b799bff](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/b799bff285499794657ab5a6b85d38432782e84f))
* update template test assertion for HTTPS HEC URL ([36880c5](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/36880c5312d29302ea12152a2cf30b5a1dd9cc07))

## 1.0.0 (2026-03-11)

### Features

* add CI auto-fix workflow for Claude Code ([#47](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/47)) ([e6eb088](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/e6eb0886054885f359d9f8797017f6029b83594e))
* add daily repo health audit agentic workflow ([#109](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/109)) ([1a89187](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/1a891877e43c1738d094ca7e177326c3209c95ba))
* add Duck Yeah Splunk app to splunk_docker role ([#24](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/24)) ([a8d162d](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/a8d162d48998a3da6c03841c537335b38176822a))
* add final PR review workflow ([#50](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/50)) ([3cbd5d5](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/3cbd5d5e4d9fb7de0ab9b35824df7a544fd9c17f))
* add GitHub Agentic Workflows ([#95](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/95)) ([70fc880](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/70fc8807ffd281b570a75612a8ac6049d566dfa3))
* add LXC pct_remote connection and Splunk Docker role [SUPERSEDED] ([#2](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/2)) ([75f5f06](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/75f5f06308b9925fe698e75f3f979bab1767ea0f))
* add mailpit and ntfy Docker roles ([#74](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/74)) ([c07da63](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/c07da63af0f611b8788f459bce8ff86c022a2716))
* add per-repo devShell replacing broken central shell reference ([#93](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/93)) ([293b6af](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/293b6affc3e0b754e64221f962ce881be113cbf8))
* add qdrant_docker role with CI fixes ([#105](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/105)) ([e7689a8](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/e7689a8900440f5fffeba98d651ce79ded2e5d3d))
* add SOPS integration for encrypted secrets at rest ([#45](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/45)) ([ceb045d](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/ceb045d4f0af045820d8159ff1d0392f6ad38138))
* add splunk_docker play to site.yml ([#11](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/11)) ([17ead61](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/17ead61d8edbb2fc008f604ad38d3b1761c89a69))
* add Terraform inventory integration infrastructure ([#4](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/4)) ([1613977](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/1613977d50aba1467818740fb666090ca84ba242))
* Add UDP syslog support and UniFi index routing ([#19](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/19)) ([72dc8ae](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/72dc8ae8113dbc98cb5dfe48fe5f366d088f77c2))
* Add UniFi Cloud TA for Splunk syslog parsing ([#20](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/20)) ([c40cd12](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/c40cd125a1717db587cdf99c7a3473fb49443c5f))
* **apt-cacher-ng:** add caching proxy role for offline apt access ([#27](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/27)) ([a52b3ba](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/a52b3bac93bbf8959d11c6dc4f5582357d8b99b7))
* auto-enable squash merge on all PRs when opened ([#87](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/87)) ([cca2682](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/cca268245893ac17aae38e67ced4bfe31f61cdf4))
* **ci:** unified issue dispatch pattern with AI-created issue support ([#73](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/73)) ([4bf6b5c](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/4bf6b5cb33d15efc65d636a5aaf64f430cb47ec9))
* configure Cribl Edge syslog listeners for all ports ([#12](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/12)) ([ad14c74](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/ad14c743280ae1020da5ddcc6e30386cff3ae8f1))
* configure Cribl Stream Splunk HEC output
  ([#13](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/13))
  ([459bcc5](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/459bcc54d7489dc4d67992109c4b595adf7fb96c)),
  closes [#8](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/8)
* **copilot:** add Copilot coding agent support + CI fail issue workflow ([#86](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/86)) ([21830a8](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/21830a8c0d45edcf8a648167ee70e9c3e81cfcc1))
* **cribl:** migrate to Docker Swarm with automated E2E validation ([#29](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/29)) ([d878715](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/d878715625d1a663084e1b742e5fae8ff556a397))
* disable automatic triggers on Claude-executing workflows ([8985b72](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/8985b7244b0c7cb532f41cac5aac3aacfdda03d7))
* **mssql_docker:** add role to deploy SQL Server 2022 via Docker Compose ([#72](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/72)) ([7a2607e](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/7a2607ecda52ac16b46801f620d6e1f021420e96))
* pipeline sync - remove splunk role, centralize constants ([#44](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/44)) ([2b663fc](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/2b663fc4544fb86b9d95139008c573af6cebdc96))
* **pipeline:** add NetFlow UDP 2055 to HAProxy and Cribl Edge ([#28](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/28)) ([6814be8](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/6814be8320c3d0eb51485b8435917200df2682cf))
* **renovate:** extend shared preset, remove duplicated rules ([#89](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/89)) ([0417581](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/04175819181efba0da00570b720312c9eb9422b3))
* switch to ai-workflows reusable workflows ([#51](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/51)) ([8e9db57](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/8e9db57e951233bb16c9320a01986845b80cbf4f))

### Bug Fixes

* Add 'always' tag to terraform inventory loader ([#21](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/21)) ([922e3e3](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/922e3e346a94751fa44d331c7d06044e18174719))
* add SSH key to VM inventory and gitignore terraform_inventory.json ([#26](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/26)) ([6226e82](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/6226e8258990e2ceca8dcc7730c9f23da9138a35))
* apt-cacher-ng proper integration + SOPS secrets clarification ([#107](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/107)) ([afa32c4](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/afa32c421e8b7e90c00424e3ed66e03f88cba870))
* bump ai-workflows callers to v0.2.9 and add OIDC permissions ([#58](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/58)) ([1731921](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/1731921ecd0f0790b1f8636e6a6f7aec24f25ee2))
* bump ai-workflows to v0.2.6 and add id-token:write ([#56](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/56)) ([73c21b8](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/73c21b8b2e16145459d1c6321debb078d76e2feb))
* bump all callers to ai-workflows v0.2.3 with explicit permissions ([#55](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/55)) ([cbe61c6](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/cbe61c6582db7d8e68066921168b3aedc55e0e5b))
* **ci:** add dispatch pattern for post-merge and bot guard for triage ([#69](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/69)) ([abb083f](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/abb083f11ce62c7bcbee5fe08162a8058edcebe6))
* Docker collection and Splunk config updates ([#25](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/25)) ([1fc88a5](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/1fc88a53c24d3df2925ff3dc17c70c2d18cbfcfd))
* **inventory:** add haproxy_group and cribl_edge dynamic groups ([#36](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/36)) ([44df9e8](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/44df9e81db44077b80c3c916a525910c26f82e12))
* **lxc:** fix proxmox_pct_remote connection vars and Docker fuse-overlayfs for ZFS-backed LXC
  ([#78](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/78))
  ([361dd6c](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/361dd6c9cab23b0b1e08d96f6c4714c3e7f3fb3b))
* **pipeline:** add Cribl config and stable syslog entry point ([#30](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/30)) ([8257488](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/825748812a89365fbafe63d99d3deb6e226f01b9))
* remove blanket auto-merge workflow ([#100](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/100)) ([559e12b](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/559e12b06bab12b3ca49dade8f65304c25ba9ff2))
* Remove broken tag-based role conditions from playbooks ([#23](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/23)) ([d40f19f](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/d40f19f6d84532ed0567fb702eb34e8e17528290))
* Remove ipaddr filter from terraform inventory loader ([#22](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/22)) ([870555d](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/870555d8a7fa62b59a7a76dba566e6bf270b50df))
* replace ansible-core with ansible in flake.nix ([#106](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/106)) ([c1d0629](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/c1d06298c30e30df829be948a5f6d9d0cba30ff6))
* use SPLUNK_ADMIN_PASSWORD envvar name to match Doppler ([#33](https://github.com/JacobPEvans/ansible-proxmox-apps/issues/33)) ([91c4a99](https://github.com/JacobPEvans/ansible-proxmox-apps/commit/91c4a990852784a910f0042c5ca0ebd301871ad7))
