# HA Coacher

An evidence-informed personal coaching workframe packaged as a Home Assistant app (formerly add-on).

It runs continuously under Home Assistant, exposes its interface through secure Ingress, persists its state in the Home Assistant data directory, can send reminders through a Home Assistant notify service, and can optionally delegate conversation to a configured Home Assistant conversation agent.

This repository is the Home Assistant port of the earlier local Python workframe. See [CURRENT_SERVER_SUMMARY.md](CURRENT_SERVER_SUMMARY.md) and [DOCS.md](DOCS.md).

The current GitHub main branch is a preview build for testing. Install it as a custom Home Assistant app repository, configure the notification service, and use Ingress to open the workframe.
