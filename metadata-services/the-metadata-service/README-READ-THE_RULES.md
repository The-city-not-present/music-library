
Main idea:
database is just a big river of entities:
entities are of 3 type:

1. just specifying some property and building up the total Graph
For example, artist is an instance of ...
So, let's call this type = "Property"

2. then, entities of type "Creative Work"
Song lyrics is a creative work. Song music is a creative work. Band members
played that song on instruments - that's a creative work. Final song - another
creative work derived from those 3. Someone made a cover - another creative work,
derived.

3. "Recording". That's a special type of creative work that catalog can
connect to. Only to creative work that is a song (a recording). Not to text or
music aside (they are creative works but not a recording). This is like
the final leaf.





Please read this conversation with ai:

So, I was thinking that all records in the database are in fact songs - some of
them meant as actual recordings, and some are meta-entities. You are suggesting
that that records in database is just a big river of everything - entities for
artists, genres, etc... Do I understand it correctly? Isn't it too much mess?
Anyway, whatever path I take, I do not want to freeze fields I need to "artist",
"album", "year", etc, this should still be flexible.

Yes — you understood me correctly. I am suggesting that your metadata database
should be a single unified river of entities, not “songs + meta-entities.”
And your instinct that this might become “a mess” is exactly the right concern.
The trick is: it only becomes messy if the relationships and types aren’t
carefully defined.

Let me clarify the design choice and show why the “everything is an entity”
model is actually simpler, safer, and more future-proof than a “songs + meta”
split — especially for the system you’re building.

1. Your current idea vs the alternative

You proposed:

database entries:
    recording
    meta-entity

I suggested instead:

database entries:
    entity
        type = recording | artist | composition | release | genre | language | ...

So yes — everything is one river.

Example:

entity: rec_001
type: recording

entity: art_004
type: artist

entity: comp_002
type: composition

entity: lang_it
type: language

Relationships connect them.

2. Why this is NOT messy (if done correctly)

Because structure lives in:

entity_type
relationship_type
property_type

Example:

rec_001 performed_by art_004
rec_001 instance_of comp_002
rec_001 language lang_it

That’s structured.

Not chaos.

Think:

Wikidata works exactly like this.

And it stores everything humanity knows in one graph.

3. Why “songs + meta” becomes harder later

Let’s try your original idea:

recording
meta-entity
..

Looks fine initially.

But then:

is this meta or recording?

Live performance
Studio session
Album
Movement II
Radio edit
Remaster
Compilation appearance

Suddenly:

classification becomes ambiguous.

Graph model avoids this entirely.

Everything is:

entity

Only type differs.



4. Recording still remains special (your key insight stays valid)

Even though everything becomes an entity:

recording still has a special rule:

catalog providers must reference only recordings

So:

entity_type = recording

becomes:

external-addressable audio object

Everything else:

metadata support structure

This preserves your architecture exactly.



5. Your real requirement (and it’s the correct one)

You said:

I do not want to freeze fields like artist, album, year

This is the critical insight.

Traditional schema:

tracks(
  title,
  artist,
  album,
  year
)

fails immediately for:

classical
folk
multi-author works
unknown composer
oral tradition
live improvisation
multi-language recordings

So instead:

store:

entities
relationships
properties

Never columns like:

artist
album
genre
year

Those become:

relations or properties.



6. Example: same recording modeled flexibly

Instead of:

title = ...
artist = ...
album = ...

You store:

rec_001 title "Moonlight Sonata"
rec_001 performed_by artist_pollini
rec_001 instance_of composition_sonata14
rec_001 recorded_at location_milan
rec_001 year 1965

Nothing hardcoded.

Everything extensible.

Forever.



7. The fear: “won’t this become chaos?”

Only if:

relationship vocabulary is uncontrolled.

So solution is:

define controlled predicates.

Example:

performed_by
instance_of
composed_by
member_of
derived_from
language
genre
recorded_at
released_as

These become your:

metadata protocol vocabulary

Like HTTP verbs:

GET
POST
PUT
DELETE

Finite.

Stable.

Clear.



8. Real-world systems that use this exact approach

Examples:

Wikidata
MusicBrainz
DBpedia
Library of Congress authority graph

They all use:

entity
relationship
property

Not rigid schemas.

Because rigid schemas break cultural datasets.




10. Practical database structure (simple but powerful)

Minimal universal schema:

entities
id
type
created_at
relationships
source_id
relation_type
target_id
confidence
source
properties
entity_id
key
value
language
confidence
source

This schema supports:

everything you described

without freezing structure

forever.



11. Why this architecture matches your long-term goal perfectly

Your system wants:

open metadata
multi-provider catalogs
replaceable components
federated ecosystem
extensible ontology

Rigid schemas block all of these.

Graph-style metadata enables all of them.









I want to start with something minimal, like artist, definitely should be, date...
I forgot about one question. In this metadata, I want to keep a clear structure
of all parties involved and their role. Like if text is written by someone -
it should be clearly recorded - who, when, what did they do. Same with music -
someone written it - it should be captured - who, when. Then, someone played,
some guitarists, vocalist... And, if a song is a derived work, like a cover.
So, I think, instead of 2 types, like "meta" and "recording", I need 3 types.
"meta" (or, whatever you call it - you don't like the word "meta") is just for
storing any property - artist, composition, ensemble, etc. Just for storing
random property. Then, 2nd type, "creative work". A text written by someone is
a creative work. Music composed is a creative work. Arrangement is a creative
work. Band members played it on musical instruments - it's a creative work.
Then, song is a creative work derived from those, from the text, music,
arrangement, recording... So, "creative work" is a 2nd type. And then, the
3rd type is actually a recording. It's a creative work that catalog can connect
to. Catalog can't connect just to text only. It can only connect to exact
recording, that combine all other parts of creative work - text, lysics, music,
etc, but a recording is a creative work itself. It's just special type, final
leaf, that catalog can connect to.

(response is probably written by already weaker model, I think it falled back to gpt-4.x, not sure)
