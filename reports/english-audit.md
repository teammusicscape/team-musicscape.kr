# English navigation audit — prepared, not published

## Scope
Deploy root: `team_musicscape_web/`. Isolated branch: `fix/english-audit`.
Original working repository: `D:/Musicscape_web`, not edited.
No subagents, remote writes, push, or production deployment.

## Findings and changes
- All 15 work pages displayed language buttons without click handlers. Added shared navigation to both language variants.
- Old homepage navigation treated extensionless clean URLs as the homepage. Shared navigation now preserves the current work, directory, query, and fragment.
- SAC and Incheon archive buttons only changed an unused data attribute. Added actual translated archive pages and round-trip navigation.
- Added an English ACC archive, with translated programme notes, credits, captions, press headlines and survey caveats. Historical role credits remain separate from prospective application roles. Korean posters, original social handles and linked Korean documents remain original artifacts.
- Updated English homepage to all four current project cards, ACC Archive/Programme links, Finland archive and the Korean site's 24 April date.
- Standardized the shadow work title to At the Edge of Shadow and Root Lee's name. Existing individual-work English narratives and media addresses retained.
- English archive menus/home links retain English; Korean-only event pages, programme book and press room are labeled.
- Unsupported ZH buttons disabled rather than silently doing nothing.
- Fixed a blank hero under reduced-motion settings in both 2025 archives and both languages.

## Verification
- Live `/work-1` EN failure reproduced before editing.
- Initial browser regression: 15 work pages failed in both .html and clean-URL forms.
- After correction: 32 homepage/work round trips pass (desktop .html and mobile clean URL).
- Three archive round trips pass at 1440 and 390 widths. ACC track, scene and gallery interactions checked. No page JavaScript errors or untranslated visible text in tested archive states (original social handles exempt).
- Static English coverage/parity check passes. 156 relative/local links resolve in 19 English pages.
- Parsed visible Korean text unchanged on all 19 paired pages, excluding newly added KO/EN controls.
- Existing ACC press article and press-room suites pass after supplying Playwright environment variables.
- Screenshots and JSON evidence: `C:/Users/immir/AppData/Local/hermes/cache/scratch/musicscape-english-audit/`.
- Browser video playback/analytics blocked during automated tests; original posters, external articles, and video playback were not re-translated or revalidated.
- Independent subagent review not run: user approval required. Local verification does not imply deployment verification.

## Release gate
Await explicit publication approval. Fetch origin again, stage only this task's files, inspect staged diff, commit without force, push only approved scope, then verify exact live routes after cache bypass.
The worktree contains unrelated checkout-induced CRLF-only differences in nested duplicate files and extracted text files. Do not stage them.
