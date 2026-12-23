// Directory of a role of the installed jacobpevans.observability collection.
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');

const ansibleHome = process.env.ANSIBLE_HOME || path.join(os.homedir(), '.ansible');
const roots = (process.env.ANSIBLE_COLLECTIONS_PATH || path.join(ansibleHome, 'collections')).split(':');

exports.observabilityRole = (role) => {
  const found = roots
    .map((root) => path.join(root, 'ansible_collections/jacobpevans/observability/roles', role))
    .find((dir) => fs.existsSync(dir));
  if (!found) throw new Error(`role ${role} is not installed; run python3 scripts/install_galaxy_requirements.py`);
  return found;
};
