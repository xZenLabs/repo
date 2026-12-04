# v0.2.6 · 2026-12-04

This update fixes an issue with the user agent sent to libgen and loading pages correctly.

# v0.2.5 · 2026-11-23

This update adds a cancel button to the search. In case you want to cancel a long running search you can press it and exit the search  process early on. The plugin will quit on cancel.

# v0.2.4 · 2026-10-09

Correctly switch to next mirror if unavailable, fix error message.

This release changes to the next mirror of LibGen when the current one is unavailable. Additionally the error messages reported on failure are improved.

Thanks to @prBigBrother for the help.

# v0.2.3 · 2026-10-02

This update adds relevance sorting to the search results.

The fallback implemented in the last version doesn't natively support sorting of the results so its added in this version on device.

# v0.2.2 · 2026-09-28

Fix No results with direct Libgen fallback.
Adds direct Libgen fallback when Anna is gone.

Since the DDoS guard seems to stay with us for a while the plugin will now directly search Libgen for queries. While the original implementation would look for results from different hosts, most files should be available on Libgen as well.

Note that search filters might not work as well as on Annas.

Also added Czech and Slovak language filters.
