#!/usr/bin/env bash
set -euo pipefail

psql "${ATLAS_DATABASE_URL:-postgresql://localhost:5432/atlas_db}" < atlas_workspace/backups/atlas_v6_2_0.sql
