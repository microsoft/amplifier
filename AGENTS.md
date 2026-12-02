# Working on Amplifier

This repository is the product front door and ecosystem entry point. Start with
[repository boundaries](docs/REPOSITORY_RULES.md) and the applicable owner.

- The [product vision and contracts](docs/product/README.md) govern the native
  Amplifier experience. Follow [Converge](https://github.com/microsoft/amplifier-converge):
  define the outcome, keep observable promises separate from design, and record
  actual evidence separately from intended behavior. Update a changed promise
  with its consumers; do not quietly contradict it in implementation.
- Keep everyday journeys short and familiar. Prefer an existing owner, useful
  defaults and a direct action over another setting, store, workflow or framework.
  Remove superseded paths together. Avoid duplicate registries or editable
  release/version lists. Simplicity means fewer decisions and failure paths.
- Native code and platform extensions belong to their platform repositories;
  the web client belongs to `microsoft/amplifier-client-web`. This repository
  owns common product agreements, branding, the consumer site and its eventual
  installer publication. Link to authoritative source instead of copying it.
- Website download facts come from the release owner; follow [site maintenance](site/README.md).
  Never claim a proposed feature is available, an unqualified target works, or
  an unavailable Recommended download is another channel. Keep a usable site
  without detection or JavaScript. Do not use the GitHub API for consumer downloads.
- Test the affected behavior. Reuse unchanged qualification; do not turn a docs
  or website change into an unrelated platform build campaign. Coordinate one
  release owner before publishing; never replace released assets.
- Keep useful evidence and recoverable commits; clean owned temporary resources
  after checking Git state, processes and dependencies. Preserve other work.
- Do not request reviews from people, agents or other chats unless the user
  explicitly asks. Preparing a PR is not permission to solicit reviewers.
