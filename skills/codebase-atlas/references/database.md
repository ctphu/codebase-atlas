# DATABASE: schema to ER diagram, data dictionary and table usage

Goal: a reader can answer "what tables exist, how they relate, what each column means, and which code reads or writes each table" from `docs/atlas/db/` alone.

## Step 1. Find the schema sources

Use the first sources that exist, in this order of trust. Record which ones you used at the top of `db/schema.md`.

1. **Schema dump dropped in by the user**: any `.sql`, `.ddl`, `.txt` or `.md` file under `docs/atlas/db/_source/`. This is the best source for a real database that has drifted from the migrations. See "Getting a dump without any install" below.
2. **Full schema files in the repo**: `schema.sql`, `structure.sql`, `db/schema.rb`, `*.dbml`, `schema.prisma`, `*.dacpac` project scripts (`*.sqlproj` with `Tables/*.sql`), database projects, `ddl/` folders.
3. **Migrations, replayed in order**: Flyway (`V<n>__*.sql`, `R__*.sql`), Liquibase (`changelog*.xml|yaml|json|sql`), golang-migrate / dbmate (`*.up.sql`), Rails (`db/migrate/*.rb`), Django (`*/migrations/*.py`), Alembic (`alembic/versions/*.py`), Laravel (`database/migrations/*.php`), Knex / Sequelize / TypeORM migrations, EF Core (`Migrations/*.cs` and the `*ModelSnapshot.cs`, which is the current state and saves replaying), Prisma (`prisma/migrations/*/migration.sql`).
4. **ORM models**: JPA/Hibernate `@Entity`, `@Table`, `@Column`, `@ManyToOne`, `@OneToMany`, `@JoinColumn`; EF Core `DbContext` + `DbSet<>` + Fluent API in `OnModelCreating`; Django `models.Model`; SQLAlchemy `declarative_base` / `Mapped[]`; Sequelize `define` / `Model.init`; TypeORM `@Entity`; Mongoose schemas; GORM structs with `gorm:` tags; Laravel Eloquent `$table`, `belongsTo`, `hasMany`; MyBatis XML mappers.
5. **Raw SQL in code**: queries in repositories, DAOs, stored procedure calls, MyBatis/Dapper/JDBC strings. Use these for table usage, and to discover tables no other source mentions (mark those INFERRED).
6. **A live database tool already available to you** (for example a database MCP server the user configured). Metadata reads only; see the rules in `SKILL.md`.

When sources disagree (a migration adds a column the dump does not have), prefer the dump for "what exists now" and note the difference in `OPEN-QUESTIONS.md`.

### Replaying migrations

Go in version order and keep a running table state: CREATE TABLE adds, ALTER TABLE ADD/DROP/RENAME/ALTER COLUMN changes, DROP TABLE removes, CREATE INDEX adds indexes, ADD CONSTRAINT adds keys. Only the final state goes into `schema.md`. If there are hundreds of migrations, prefer a snapshot file (EF Core ModelSnapshot, Rails `schema.rb`, Django latest state through the models) and use migrations only to fill gaps.

### Getting a dump without any install

If the repo has no reliable schema, tell the user they can export it from the database client they already use, with no new software, and drop the file into `docs/atlas/db/_source/`:

- **SQL Server (SSMS)**: right-click the database → Tasks → Generate Scripts → schema only. Or run in a query window and save the result as text:
  ```sql
  SELECT s.name AS schema_name, t.name AS table_name, c.name AS column_name,
         ty.name AS data_type, c.max_length, c.is_nullable, c.is_identity
  FROM sys.tables t JOIN sys.schemas s ON s.schema_id = t.schema_id
  JOIN sys.columns c ON c.object_id = t.object_id
  JOIN sys.types ty ON ty.user_type_id = c.user_type_id
  ORDER BY s.name, t.name, c.column_id;

  SELECT fk.name, OBJECT_NAME(fk.parent_object_id) AS from_table, cp.name AS from_column,
         OBJECT_NAME(fk.referenced_object_id) AS to_table, cr.name AS to_column
  FROM sys.foreign_keys fk
  JOIN sys.foreign_key_columns fkc ON fkc.constraint_object_id = fk.object_id
  JOIN sys.columns cp ON cp.object_id = fkc.parent_object_id AND cp.column_id = fkc.parent_column_id
  JOIN sys.columns cr ON cr.object_id = fkc.referenced_object_id AND cr.column_id = fkc.referenced_column_id;
  ```
- **PostgreSQL / MySQL / MariaDB (DBeaver, pgAdmin, Workbench, DataGrip)**: "Generate SQL → DDL" on the schema, or:
  ```sql
  SELECT table_schema, table_name, column_name, data_type, is_nullable, column_default
  FROM information_schema.columns
  WHERE table_schema NOT IN ('pg_catalog','information_schema','mysql','performance_schema','sys')
  ORDER BY table_schema, table_name, ordinal_position;

  SELECT tc.table_name, kcu.column_name, ccu.table_name AS to_table, ccu.column_name AS to_column
  FROM information_schema.table_constraints tc
  JOIN information_schema.key_column_usage kcu ON tc.constraint_name = kcu.constraint_name
  JOIN information_schema.constraint_column_usage ccu ON ccu.constraint_name = tc.constraint_name
  WHERE tc.constraint_type = 'FOREIGN KEY';
  ```
  (On MySQL, read foreign keys from `information_schema.KEY_COLUMN_USAGE` where `REFERENCED_TABLE_NAME IS NOT NULL`.)
- **Oracle (SQL Developer)**: right-click the schema → Export → DDL only. Or query `ALL_TAB_COLUMNS` and `ALL_CONSTRAINTS` / `ALL_CONS_COLUMNS` for constraint type `R`.

These are suggestions for the user to run themselves. Do not run anything against their database unless a tool for it is already available to you, and then only metadata reads.

## Step 2. Write `db/schema.md`

Format is in `formats.md`. For each table: purpose (one line, INFERRED unless a comment or doc says it), columns with type, nullability, default, key marks (PK, FK → table.column, UQ), indexes, check constraints, and notable triggers. Group tables by business domain: the code's domains when it is organised that way, otherwise domains inferred from table names and foreign-key clusters (mark the grouping INFERRED). Tables that fit no domain go under `misc`. Also list views, stored procedures and functions with one line each, and enums or lookup tables with their values when they are defined in code or seed files.

For schemas over about 60 tables, keep `schema.md` as a table-of-tables (name, domain, one-line purpose, link) and put each domain in `db/domains/<domain>.md`.

## Step 3. Write `db/er.md`

One Mermaid `erDiagram` per domain, plus one overview diagram with table names and every relationship (inside and across domains) but no columns. Tables with no relationships are left out of the overview and shown in their domain diagram. Keep each diagram under about 25 tables.

Mermaid types: write the base type only (`numeric`, `varchar`, `bigint`), because lengths and commas such as `NUMERIC(12,2)` break the diagram. The full type lives in `schema.md`. Cardinality comes from the keys:

- FK column NOT NULL and not unique → `||--o{` (parent has many, child must have parent).
- FK column nullable → `|o--o{`.
- FK column unique → one-to-one, `||--o|`.
- Join table with two FKs as its key → show as two one-to-many relations to the join table, and note "many-to-many via <table>".

Tables with no relations (logs, audit, staging) still appear in their domain diagram as an entity with no lines, so nothing is missing from the picture. Relations that exist only in ORM code (no FK in the database) are drawn too, with the label marked `(ORM only)`. In domain diagrams, list all columns when the domain has 8 tables or fewer; otherwise list just PK and FK columns, since `schema.md` has the rest.

## Step 4. Write `db/table-usage.md`

One row per (table, file, symbol, access). Two kinds of rows:

- **Direct rows**: the function that issues the SQL or calls the ORM/repository method on that table. Access is one of `read`, `write`, `delete`, `ddl`, `proc` (calls a stored procedure that touches it).
- **Via rows**: when direct access sits in a data layer (repository, DAO, mapper), also add one row for each first caller outside that layer, with access `via-read`, `via-write` or `via-delete` and the data-layer symbol in the Via column. This makes "which business code touches table T" a single search, and makes the module counts below meaningful. Go only one hop up, to the first caller outside the data layer; deeper callers come from `graph/edges.md`.

Find usage through:

- Repository / DAO / model classes mapped to the table (the ORM entity's file counts as `read+write` only if it has query methods; otherwise record the files that use the repository).
- Raw SQL strings: search for `FROM <table>`, `JOIN <table>`, `INTO <table>`, `UPDATE <table>`, `DELETE FROM <table>`, case-insensitive, and for the ORM entity name.
- Stored procedures: record the procedure in `schema.md` and the calling code here with access `proc`.

After the rows, add a short "Unused tables" list (no code found) and "Hot tables" (touched by 4 or more modules, counting via rows). Both go into `OPEN-QUESTIONS.md` too when they look surprising.

## Step 5. Link back

Each module page lists the tables it touches (with access) and links to `db/schema.md#<table>`. Each flow lists the tables at each step. `INDEX.md` gets a database summary: engine, schema source, table count, domains, link to the overview ER diagram.
