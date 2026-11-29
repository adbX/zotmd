# Roadmap

ZotMD synchronizes one personal Zotero library and its PDF annotations to generated Markdown notes. Version 0.4 established a safe one-way synchronization contract that preserves concurrent local changes and makes interrupted writes recoverable. Version 0.5 added a separate immutable paper-source API over Zotero 10's local HTTP API. Version 0.6 expands that API from manually tagged records to the complete non-trashed bibliography.

## Product direction

The 0.6 paper-source implementation reads one stable personal-library snapshot, excludes standalone notes and attachments, and validates already-local stored PDFs without using synchronization configuration or state. It returns unresolved bibliographic items with stable diagnostics, including a missing-PDF diagnostic, instead of hiding them. The implementation is complete but not published; the existing note synchronizer remains on the Web API.

Later work will connect the all-library source API to paper catalogs and portable processing manifests. It may also improve configuration diagnostics, template tooling, and source coverage. New capabilities must preserve deterministic output, read-only remote access, dry-run immutability, and recoverable local mutations.

## Scope

Group libraries, linked-file copying, and bidirectional synchronization remain outside the current product scope. They require separate identity, ownership, and conflict-resolution designs rather than extensions to the personal-library contract.
