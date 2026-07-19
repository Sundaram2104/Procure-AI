# Backlog

Ideas and future improvements recorded here instead of being built now, per
the "ship the MVP first" directive. Nothing on this list should be started
until M9 (Customer Validation) is complete and priorities are set from real
user feedback.

## Deferred product features (post-MVP, per prior planning)
- Purchase Requests (formal pre-RFQ request/approval step)
- Goods Receipt
- Invoice Matching (3-way match)
- Budgeting
- Accounting integrations (QuickBooks, Zoho Books, Tally, Xero)
- Negotiation AI / negotiation copilot
- Procurement Memory (conversational knowledge engine across purchase history)
- Procurement Brief / AI-generated homepage summary
- Analytics dashboards (executive savings dashboard, spend analytics)
- Email automation (AI-drafted RFQ/reminder/negotiation/PO emails)
- Multi-level approval workflows
- Multi-level roles/permissions (beyond the single "admin" role)
- Notifications (email/Slack/Teams)
- AI agents (multi-step planning/tool loops)
- External market/commodity pricing APIs
- Vendor self-serve portal (magic-link quote submission without a buyer uploading on their behalf)
- CSV quote upload (PDF + Excel cover real vendor behavior for now)
- Contract lifecycle management

## Deferred technical/infra decisions
- Staging environment — revisit once there are paying customers relying on uptime, or at M9, whichever comes first.
- Docker / containerization — revisit if a second engineer joins or environment parity becomes a real problem.
- CI pipeline beyond Vercel/Railway's built-in deploy-on-push — revisit if test suite grows large enough that pre-deploy checks become valuable.
- Hard-delete vs. archive for vendors — currently planned as archive-only (status flag) to avoid cascade-delete complexity with attached quote history.
- Multi-role permission system — schema already carries `org_id` on every table so this is additive later, not a migration.

## Notes for future milestones
- Milestone 1 must implement `app/auth/dependencies.py` (JWT verification) and wire `middleware.ts` route protection — both are currently placeholders.
- Milestone 1 introduces the `organizations` module's real router/service (currently just a README placeholder).
- `alembic/env.py` has a comment marking where future model imports get added — needed before the first `alembic revision --autogenerate` will detect any tables.
