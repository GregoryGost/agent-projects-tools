# Template choice and binding

Use JdbcTemplate for positional parameters and low-level callbacks, NamedParameterJdbcTemplate for named parameters and list expansion, or JdbcClient for a supported fluent query or update. Keep advanced batch and procedure work on an appropriate existing API. Avoid duplicating template configuration.

Define empty-list semantics before expanding an IN clause. Bound lists by dialect and driver limits. Specify SQL types for ambiguous nulls. Use an explicit RowMapper for nontrivial conversions. Check single-result exceptions, generated key columns and optimistic update counts.
