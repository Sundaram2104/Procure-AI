"""
Placeholder for Milestone 1 (Auth + Organization).

This file will contain:
  - verify_jwt(token): decodes and validates a Supabase-issued JWT using
    SUPABASE_JWT_SECRET (no network call needed).
  - get_current_user(...): a FastAPI dependency that extracts the verified
    user from the request's Authorization header.
  - get_current_org(...): a dependency that resolves the user's org_id,
    used to scope every database query in every module.

Kept empty (rather than half-built) for Milestone 0 so the folder structure
matches the architecture spec without getting ahead of the roadmap.
"""
