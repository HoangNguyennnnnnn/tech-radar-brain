---
type: rss-capture
created: 2026-12-21
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://colinhacks.com/essays/typescript-content-mappers
published: "Sun, 20 Dec 2026 07:48:49 +0000"
---

# TypeScript's new Content Mapper API is a big deal

> Nguồn: https://colinhacks.com/essays/typescript-content-mappers · 📅 Sun, 20 Dec 2026 07:48:49 +0000

TypeScript's new Content Mapper API is a big deal 

Colin McDonnell @colinhacks 

published December 11th, 2026 

TypeScript 7.1 is quietly including a feature nobody really saw coming: Content Mappers . It's a true, first-party plugin system built directly into the TypeScript compiler. If you build dev tools of any kind, this is a whole new way to integrate external tools straight into TypeScript projects without LSP hacks or magic. 
The code below type-checks using vanilla TypeScript. Yes, you really can import .sql , .toml , and more directly from a .ts . Hover any variable to see its type signature. 

import { function createApp < Props >( rootComponent : DefineComponent < Props >, rootProps ?: Props ) : { mount ( selector : string ) : void ; } createApp } from "vue" ; import const getAuthor : Query <{ id : number ; }, { id : number ; name : string ; post_count : number ; }, "maybeOne" , "postgres" > getAuthor from "./get_author.sql" ; import const config : { readonly counter : { readonly label : "Posts" ; readonly initial : 0 ; }; } config from "./config.toml" ; import const Counter : DefineComponent <{ label : string ; initial : number ; }> Counter from "./Counter.vue" ; const author = await const getAuthor : Query <{ id : number ; }, { id : number ; name : string ; post_count : number ; }, "maybeOne" , "postgres" > getAuthor . Query < { id : number; }, { id: number; name: string; post_count: number; }, "maybeOne" , "postgres" > . run (client: unknown, params: { id: number; }): Promise <{ id : number ; name : string ; post_count : number ; } | null > run ( const db : unknown db , { id : number id : 1 }); 
const author : { id : number ; name : string ; post_count : number ; } | null 
createApp <{ label : string ; initial : number ; }>( rootComponent : DefineComponent <{ label : string ; initial : number ; }>, rootProps ?: { label : string ; initial : number ; } | undefined ) : { ... ; } createApp ( const Counter : DefineComponent <{ label : string ; initial : number ; }> Counter , { label : string label : const config : { readonly counter : { readonly label : "Posts" ; readonly initial : 0 ; }; } config . counter : { readonly label : "Posts" ; readonly initial : 0 ; } counter . label : "Posts" label , initial : number initial : const author : { id : number ; name : string ; post_count : number ; } | null author ?. post_count : number | undefined post_count ?? const config : { readonly counter : { readonly label : "Posts" ; readonly initial : 0 ; }; } config . counter : { readonly label : "Posts" ; readonly initial : 0 ; } counter . initial : 0 initial , }); 

When you edit get_author.sql , config.toml , or Counter.vue and save, any .ts file importing it picks up the new types right away without generating .d.ts files on disk or running a background watcher. 
Ten years of workarounds 
For TypeScript's entire life, the compiler has only known .ts , .js , and .json . (Okay fine, plus .tsx , .jsx , .mts , .mjs , .cts , .cjs , .d.ts , .d.mts , .d.cts ...you get the idea.) 
Most real apps aren't made of those formats alone. They're full of .vue , .svelte , .astro , .mdx , .css , .sql , .graphql , .toml , .yaml , and .env files. 
Since tsc couldn't read any of them, the ecosystem spent a decade building workarounds: 
Codegen watchers ( graphql-codegen , prisma generate , sqlc , typed-css-modules ). Run a daemon that spits out .ts or .d.ts files on disk every time you edit a source file, then spend your week dealing with stale outputs, merge conflicts, and CI drift. 
Wrapper compilers ( vue-tsc , svelte-check , astro check ). Instead of writing generated files to disk, frontend frameworks monkey-patched tsc in memory and shipped a parallel CLI and editor plugin to check .vue or .svelte files directly. When TypeScript 7 moved to Go, JS monkey-patching stopped working anyway. 
Rewriting everything in TypeScript . Tagged templates, query builders, ORM DSLs, and typed .env schemas - we kept dragging non-JS formats into .ts files because leaving TypeScript meant losing type checking. 
None of these are great. You either gave up static types, babysat a codegen watcher, or crammed another language into a TypeScript DSL. 
A real plugin system for tsc 
Content Mappers are the real, first-party plugin system for tsc people have been wanting for a decade. (Uh, pay no heed to the fact that a TypeScript plugin API has existed for 9 years...it's for LSPs and no one uses it.) 
With Content Mappers, both tsc and your editor talk to an external executable over JSON-RPC on stdio. There's no magic - you register the package in tsconfig.json : 
tsconfig.json 
{ "compilerOptions" : { /* ... */ }, "contentMappers" : [ { "package" : "reylo" }, { "package" : "css-modules-content-mapper" } ] } 
The package itself declares a command to launch and default file extensions in package.json : 
node_modules/reylo/package.json 
{ "typescript" : { "contentMapper" : { "exec" : [ "node" , "src/mapper.js" ], "extensions" : [ ".sql" , ".reylo.yaml" , ".reylo.yml" ] } } } 
When tsc sees an import for a registered extension, it sends the file contents to the mapper process and gets back a virtual TypeScript module. 
Note — Content Mappers only handle type checking ( tsc and your editor). TypeScript won't emit JS for mapped files, so you still pair them with a bundler plugin (Vite, webpack, Next.js) or a Node --import loader for runtime. In practice, one package ships both on top of the same parser so types and runtime don't drift - see Reylo's installation docs for an example. 

A mapper can also return two extra things that make editing feel native. 
Diagnostics let a mapper surface syntax or domain errors from the source file - a bad column in .sql , a malformed .csv row - as normal tsc errors at the right line and column. 
A misspelled column in get_author.sql shows up in both the editor and tsc. 
Span mappings tie ranges in the virtual TypeScript back to positions in the original file, so hover, go-to-definition, and rename work inside non-TS files too. Frameworks like Vue used to maintain a dedicated language server ( Volar ) and wrapper CLI ( vue-tsc ) just to pull this off. With span mappings, stock tsc and TypeScript 7's built-in language server handle it directly. 
Hover, symbol highlighting, go-to-definition, and rename inside Counter.vue, powered directly by TypeScript 7's built-in language server. 
Because mappers execute external code, CLI runs require --runExternalCode ( tsc --noEmit --runExternalCode ), and VS Code gates them behind workspace trust. And since the protocol is just JSON-RPC over stdio, a mapper doesn't have to be written in JavaScript - it can shell out to Rust or Go, or talk to a live database. 
Use cases 
The TypeScript team introduced Content Mappers so frontend frameworks like Vue , Svelte , Astro , Ember , and MDX could work with TypeScript 7's Go compiler without parallel *-tsc wrappers. That same mechanism applies to any file format you import into TypeScript. 
Type-safe SQL imports 
Reylo is a Content Mapper that lets you import SQL files with full type information. (Disclosure: I built it.) Write a plain .sql file: 
get_author.sql 
select u . id , u . name , count ( p . id ):: int as post_count from users u left join posts p on p . user_id = u . id where u . id = :id:: int group by u . id 
And import it straight into TypeScript with your database client (here, postgres.js ): 
main.ts 
import function postgres ( url : string ) : postgres . Sql postgres from "postgres" ; import const getAuthor : Query <{ id : number ; }, { id : number ; name : string ; post_count : number ; }, "maybeOne" , "postgres" > getAuthor from "./get_author.sql" ; const const db : postgres . Sql db = function postgres ( url : string ) : postgres . Sql postgres ( const process : { env : { DATABASE_URL ?: string | undefined ; }; } process . env : { DATABASE_URL ?: string | undefined ; } env . DATABASE_URL ?: string | undefined DATABASE_URL ! ); const author = await const getAuthor : Query <{ id : number ; }, { id : number ; name : string ; post_count : number ; }, "maybeOne" , "postgres" > getAuthor . Query < { id : number; }, { id: number; name: string; post_count: number; }, "maybeOne" , "postgres" > . run (client: postgres.Sql, params: { id: number; }): Promise <{ id : number ; name : string ; post_count : number ; } | null > run ( const db : postgres . Sql db , { id : number id : 1 }); 
const author : { id : number ; name : string ; post_count : number ; } | null 

How it works — Reylo's mapper parses your .sql files directly and checks them against your dev database (Postgres, MySQL, SQLite, or DuckDB) with a Rust engine to infer parameter types, column types, nullability, nested JSON shapes, and row cardinality. Rename a column in Postgres or mistype a query in .sql , and tsc flags it immediately. At runtime, the bundler plugin compiles each .sql file to a tiny JS module - there's no Rust engine in production. Read more at reylo.dev . 

Typed CSS Modules 
The css-modules-content-mapper package (by Remco Haszing and Brody McKee ) replaces the classic declare module "*.module.css" { const s: Record<string, string>; export default s; } hack with real generated types for your class names: 
button.module.css 
.button { padding : 8 px 16 px ; } .primary { background : #ec556a ; } 
Import it in TypeScript: 
Button.tsx 
import const styles : { readonly button : string ; readonly primary : string ; } styles from "./button.module.css" ; const styles : { readonly button : string ; readonly primary : string ; } styles . primary ; 
primary : string 
const styles : { readonly button : string ; readonly primary : string ; } styles . primry ; Property 'primry' does not exist on type '{ readonly button: string; readonly primary: string; }'. Did you mean 'primary'? 

You get autocomplete, go-to-definition back to .module.css , and real type errors on typos - without running a typed-css-modules watcher in the background. 
Typed GraphQL queries 
The @gql.tada/content-mapper package (from gql.tada ) lets you write operations in plain .graphql files and import them straight into TypeScript as typed gql.tada documents: 
pokemons.graphql 
query Pokemons ( $limit : Int = 10 ) { pokemons ( limit : $limit ) { id name } } 
Import the query directly in TypeScript: 
main.ts 
import type { type ResultOf < T > = T extends TadaDocumentNode < infer R , unknown > ? R : never ResultOf , type VariablesOf < T > = T extends TadaDocumentNode < unknown , infer V > ? V : never VariablesOf } from "gql.tada" ; import { const Pokemons : TadaDocumentNode <{ pokemons : Array <{ id : string ; name : string ; }>; }, { limit ?: number | null | undefined ; }> Pokemons } from "./pokemons.graphql" ; type Data = type ResultOf < T > = T extends TadaDocumentNode < infer R , unknown > ? R : never ResultOf < typeof const Pokemons : TadaDocumentNode <{ pokemons : Array <{ id : string ; name : string ; }>; }, { limit ?: number | null | undefined ; }> Pokemons >; 
type Data = { pokemons : { id : string ; name : string ; }[]; } 
type Vars = type VariablesOf < T > = T extends TadaDocumentNode < unknown , infer V > ? V : never VariablesOf < typeof const Pokemons : TadaDocumentNode <{ pokemons : Array <{ id : string ; name : string ; }>; }, { limit ?: number | null | undefined ; }> Pokemons >; 
type Vars = { limit ?: number | null | undefined ; } 

Every operation and fragment becomes a named export checked against your GraphQL schema, with GraphQL syntax errors and missing fields reported on the .graphql file itself instead of running a graphql-codegen watcher. 
And a lot more already out there 
People have already built Content Mappers for all kinds of formats (tracked in awesome-content-mappers ): 
Motherload - TOML, YAML, JSONC, CSV, Markdown with typed frontmatter, and .env files 
@sanity-labs/groq-content-mapper - GROQ queries checked against a Sanity schema 
proto-mapper - Protocol Buffers as gRPC clients, handlers, and messages 
json-schema-content-mapper - JSON Schema files imported as TypeScript types 
interstage - WGSL GPU shaders typed as TypeGPU modules 
ts-polyglot - functions imported from C, C++, and Rust files via Node-API 
Workman - a standalone programming language with its own Content Mapper 
prompt-content-mapper - typed placeholders for Mustache prompt templates 
content-mapper-auto - has Claude implement a module described in plain English 
Where this goes next 
With coding agents, people are building entire custom toolchains on a whim: 
Custom programming languages and DSLs 
Component systems and template formats 
Query languages, schemas, and config formats 
Getting real TypeScript integration used to be the hardest part of shipping any of those. Content Mappers blow the doors open for experimenting with this stuff - you can invent a new file format on a weekend and plug it straight into tsc and VS Code. 
TypeScript 7.1 is out now ( npm install -D typescript ). Grab content-mapper-starter if you want tsc plus runtime loaders wired up out of the box, and go build something weird. 

Read on 

Introducing Zod Codecs 
Aug 2025 

Making AI resources auto-discoverable via package.json 
Jul 2025 

Live types in a TypeScript monorepo 
May 2024
