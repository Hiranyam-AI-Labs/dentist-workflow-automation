# Screen-by-screen UI/UX review and correction

Baseline **2026.11.15.1** | Effective **15 November 2026**

Every UI task includes design review, implementation corrections and verification before developer delivery. This applies to new screens, component changes, redesigns and UI bug fixes on websites, portals, dashboards and mobile apps. Agents own this work before client UAT. Aim for a neat, clean, professional experience comparable to excellent products in the same domain. A requested “top 100 website” quality level is a design ambition; never invent a ranking or certification.

## Define the review scope

Inventory every affected screen, route, overlay, role and state in the active OpenSpec change using the local screen-review template. For a new product or full redesign, inventory every screen. For a scoped change, include each consumer of a changed shared component and all connected journeys; record the coverage boundary. Do not claim a whole-product review from a home-page screenshot or a sample of components.

Agree observable design criteria from the existing brand, product requirements and approved references. Preserve domain-authentic content and the established design system. Consistency, clarity, accessibility and task completion take precedence over decoration. Reuse tokens and tested components; fix a shared root cause centrally and recheck its consumers. No reference asset may introduce unapproved licensing or client-data exposure.

## Inspect every screen and its states

| Area | Required inspection and correction |
| --- | --- |
| Layout | Grid and baseline alignment, consistent gaps/padding/margins, balanced whitespace, content widths, hierarchy, wrapping and scroll behavior; no clipping, overlap or unintended horizontal overflow |
| Components | Buttons, forms, selects, cards, tables, navigation, menus, dialogs, drawers, tooltips, icons and images; consistent variants, dimensions, borders and interaction behavior |
| Typography and content | Readable scale, line heights, weights, units/numbers, truncation with access to full content, long text and supported scripts; authentic labels, helpful microcopy and no placeholders |
| Visual system | Consistent colour, contrast, surfaces, elevation and iconography; appropriate image crop/quality; no broken assets or accidental browser-default controls |
| Interaction | Every control works; keyboard order and visible focus, hover/pressed/selected/disabled states, validation, recovery, dialog focus/close behavior and destructive-action safety |
| Data states | Loading, empty, populated, error, permission-denied and success states where applicable; long lists, long labels, missing images and slow/offline behavior when supported |
| Responsive behavior | Project-supported browsers, narrow/wide widths, mobile portrait/landscape, tablet and desktop; touch targets, zoom/text scaling, safe areas, sticky layers and soft-keyboard interactions where applicable |
| Accessibility | Accessible names, semantic structure, keyboard operation, contrast, reduced motion, focus visibility and screen-reader checks appropriate to the changed flow |
| Branding | Correct client identity and domain style; Powered by Hiranyam AI Labs retained and never covering actions, content, pagination or safe areas |

Use the project's declared viewport matrix and stricter existing product rules. Test intermediate widths and content extremes where layout breaks, not just device presets. Automated accessibility and overflow checks support direct visual and interaction review; screenshots alone do not verify behavior. Mobile browser emulation is not a physical handset check.

## Review, repair, repeat

1. Run the actual application with synthetic data and capture the tested revision, environment, browser/device, viewport, role and state.
2. Open each inventoried screen/state; inspect visually and exercise its controls and connected journey. Record every component, alignment, content, responsiveness or interaction issue with its location, reproduction and evidence.
3. Fix confirmed applicable issues, including minor polish defects. Recheck the same screen/state and all affected component consumers. Capture before/after evidence for meaningful corrections and run relevant functional regressions.
4. Repeat until the scoped review criteria pass. Keep unresolved issues visible as FAIL or BLOCKED with the next action. Do not waive a defect or missing screen to meet a token budget or delivery date.
5. Record the completed coverage matrix and final evidence in the active change. A generated checklist or document is not a product review. Manual visual inspection and automated checks must be reported separately.

Applicable browser release verification runs equivalent cases with explicit headless false and headless true, using the same identified artifact. Missing browser modes, display, access, test data or required devices remain BLOCKED. Existing security, privacy, performance, physical-device and release gates still apply; design approval cannot authorize deployment.

## Evidence and acceptance

Each screen/state result identifies screen/route, role, requirement, component, viewport/device, revision, method, actual outcome, finding ID, fix and retest evidence. Use PASS, FAIL, BLOCKED, NOT_RUN or justified NOT_APPLICABLE. The review passes only when all required scoped screens/states have actual evidence, all confirmed scoped findings are corrected and rechecked, and required regressions pass. Preserve the issue-to-fix-to-retest trail; a review cannot claim perfection beyond its tested scope.

See [UI/UX design](ui-ux-design-standards.md), [testing](testing-standards.md), [browser modes](browser-testing-standard.md), [developer QA](developer-testing-strategy.md) and [security](security-standards.md). The installed template is docs/engineering/UI_SCREEN_REVIEW_TEMPLATE.md; copy it into the active change rather than editing the generated baseline.
