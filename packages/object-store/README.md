# Object Store package

Reserved for RustFS/S3 access. Every object key must carry an immutable tenant prefix such as `tenants/<tenant_id>/...`; callers must never construct cross-tenant paths from untrusted input.
