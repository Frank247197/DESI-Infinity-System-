# Integration checklist for DESI∞ V6.2.0

- [ ] Back up the existing repository.
- [ ] Create a feature branch.
- [ ] Copy this package without replacing existing core files.
- [ ] Review package dependencies and license.
- [ ] Run `python -m pip install -e ".[dev]"`.
- [ ] Run `pytest`.
- [ ] Create a local catalogue with `desi-resources init`.
- [ ] Review all resource candidates before approval.
- [ ] Connect ATLAS through the metadata bridge only after access-control review.
- [ ] Add integration tests before enabling any network adapter.
- [ ] Keep large objects outside Git and document their stable locations.
