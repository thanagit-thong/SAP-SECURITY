# SAP SecOps Central | Operations Studio v3.2

An offline, browser-based prototype that bundles Event Monitor, Secure Configuration, Data Sources & Refresh, Policy Library, and Exceptions & Approvals. All data, identities, audit entries, approvals and escalation states are synthetic. There is no SAP, Microsoft Sentinel, SecurityBridge or ticketing connection.

## Run and rebuild

Open the supplied HTML in a modern browser. To rebuild from source, run `python build.py`, then open the generated HTML. No browser dependency or package installation is required. The app uses HTML, CSS and JavaScript and is a standalone rebuild, not a patch against the previous React source. It does not migrate records from a prior demo. Local storage persists demo state where the browser permits it; clear the `secops-studio-v3` storage key to start over. Keep real audit logs, secrets and credentials out of the demo.

- `index.html` is the shell and offline content policy.
- `css.css` contains the responsive theme and responsive font scaling and reduced-motion-aware event highlights.
- `engine.js` defines mock inputs, detection correlation, window scheduling and approval decisions.
- `app.js` contains fixtures, UI, navigation, local persistence and a simulated scheduler.
- `smoke.py` exercises the user journey in Playwright Chromium. With Python Playwright installed, run `playwright install chromium`, then `python smoke.py`. Use `CHROMIUM_PATH` if using an existing Chromium installation.

## Demonstrate the workflows

1. Select **PRD**, then **Secure Configuration > Gateway & RFC**. Try Current demo, Verified remediation, and Missing PRD ACL evidence. A configuration event does not change the posture score. Evidence is hypothetical and expected values are demo settings, not universal SAP requirements.
2. In **Exceptions & Approvals** as the management risk owner, open `EX-DEMO`. Enter a rationale and approve the grace period. The finding remains failed. In **Data Sources & Refresh**, advance the demo clock by three hours. The expired request shows escalation due if the check still fails. No ticket or notification is sent. To test a new request, choose another eligible failed check or start from a fresh session and let the seed exception expire first.
3. In **Policy Library**, choose an analyst identity. Draft a risk category, a threshold rule, or a scoped numeric baseline overlay for an existing check. Preview or replay it, then submit it. Close the drawer, switch to Technical reviewer, and reopen the version to review. A rule or risk category requires the management risk owner; a baseline requires both SAP Platform and SAP IAM approvers. Rule replay uses up to 24 hours of synthetic events. Custom rules can reference an active risk category for their scope. Starter rules are immutable here.
4. Use **Data Sources & Refresh** to configure source cadence separately from screen refresh. Choose 45 minutes and advance the demo clock to see the next due time move by a full 45 minutes. Use the outage toggle to observe stale evidence. The scheduler runs in the browser while open and reconciles deadlines when reopened; it is not a background production job. Freshness thresholds are separate from intervals: a cadence longer than the freshness limit can legitimately show a delayed source.

## Production integration boundaries

Do not repurpose the HTML as a production control plane. Port the view/state boundaries to the existing React application and introduce a server API, real identities, an immutable audit trail, a database and a monitored scheduler. A suggested read model is `/api/events`, `/api/alerts`, `/api/posture`, `/api/source-health`, with cursor-based event reads and UTC timestamps. Evidence should include a stable source reference, actual value, source, target instance/client, captured time, and provenance. Separate alert, investigation case, control finding, policy version and exception records.

Use a scope-limited, read-only backend identity for Azure Monitor Logs where SecurityBridge already forwards to Sentinel; confirm workspace schema and availability. Keep SOC alert creation in Sentinel. Use a supported SecurityBridge evidence export or approved read-only SAP collectors for configuration. Read effective Gateway access policy per instance, not just configured paths. Keep BTP audit and GRC authorization evidence distinct from ABAP audit records. Never store SAP credentials in the browser and do not invent SAP interfaces.

Enforce Entra ID and environment-scoped permissions server-side; use non-self approval with a verified approver matrix. Persist UTC `next_run_at` per collection job, checkpoint inputs, use stable IDs, and use server-side leases and idempotent jobs. Run expiry independently of browser state and maintain the failed finding even while escalation is deferred. If applicable, integrate the approved ticketing system as the formal system of record. Use separate authorization and audit paths for exports, policy publication and exception approval.

## Appearance

Use **Appearance** in the header to combine Dark or Light mode with Aurora Blue, Deep Violet, Jade Circuit, Copper Ember, or Graphite, and Modern Sans, Humanist Sans, Editorial Serif, or Terminal Mono. Font stacks use locally installed fonts and require no network. Choose Small (13 px), Medium (14 px) or Big (17 px) base text. Still mode disables event motion without hiding alert text; system reduced-motion preferences take priority. Selections are stored locally where browser settings permit it.

## Version 3.1 operator quick start

- On Command Center select **Simulate QAS to PRD RFC**. This adds a synthetic correlated RFC record only. No request is sent to SAP. The route animates once, and an approximately two-second border pulse draws attention to the new Critical detection. Inspect shows source and target system/client and the evidence basis. Acknowledge clears the banner, not the alert or case. The rule requires correlated evidence, a non-production source and production target, and explicit absence of a matching approval in the demo. It does not infer SAP origin from IP alone or mark ordinary RFC traffic Critical.
- In **Policy Library**, choose Detection rules, Custom baselines or Risk categories and click **Create policy**. If you are reviewing, use **Switch to demo analyst**. Edit Draft, Tested or Returned unpublished versions; editing resets the state to Draft and requires a new preview. Delete draft requires confirmation and retains a deletion entry in the local audit trail. Approved versions cannot be edited or deleted; create a new version instead.
- In **Appearance**, change font size without resetting the color palette or font family. Preferences are local to the browser. Local file storage behavior can vary by browser and file location.

## v3.2 investigation workflows

- `investigation.js`: deterministic advisor playbooks, candidate matching around the anchor event, and scoped, selectable activity timeline. A related record is a lead, not proof of cause or identity. All remediation is advisory.
- Policy Save uses one validation/commit handler, with inline feedback. Baseline choices are scoped to the selected system. Drafts use this browser's local storage; authorized review remains simulated.
- Chromium regression tests exercise the RFC and authentication advisor, timeline event navigation and return, policy validation, and saving a BTP baseline and finding it after reload.

## v3.3 | SAP Security Baseline v2.6

The Secure Configuration catalog imports 217 individually identified controls, 38 requirement-bearing context rows, and 253 supporting rows from the workbook's ECS ABAP, HANA, Java, and S/4HANA 2025 sheets. It preserves source rows and current/2025 IDs where available. The six BTP identity-provider entries retain their current IDs with a blank 2025 index. Group headings and Java/standalone Gateway inheritance references are context, not duplicate controls. The source workbook is unchanged and is not bundled.

The catalog is a reference, not an approved production policy. Existing synthetic checks and star ratings are intentionally separate. Mapped demo links provide supporting context but never establish compliance with a compound requirement. Source sheet cross-references are not validated equivalence assertions. The ECS ICF cross-reference mismatch is flagged in its detail view. Use the catalog to select controls and confirm platform/release applicability, runtime evidence, and approval ownership before adding production assessment logic.

`python import_baseline.py /path/to/Security_Baseline_Template_V2.6.xlsx` regenerates the embedded catalog. `python build.py` rebuilds the self-contained HTML. `smoke.py` includes browser checks for catalog filtering, pagination, source/evidence drill-down and a 217-row CSV export.
