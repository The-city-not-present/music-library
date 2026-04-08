The idea:
completely separate components with dedicated role.
Each is considered as

component = capability provider

This is something broader than just component = web service
For example, I can think of an app, that is still build implementing all these
components, each with its dedicated role, but all implemented locally
within same app, without any internet connections at all.

So, the components are:
1. metadata-services
Should be just a database of unspecified size that
captures all what is known. No matter what we deal with - music distributed
officially through albums, EPs, random records from pop singers, or from
movies, or classical music, or podcasts, or just random recordings made by you.
Just whatever tags you assign - should be captured. But we don't put any effort
in organizing music well - that would be too much of effort. Maybe we'll
manage to sync with musicbrainz, or wikidata, or last.fm, or other sources
later - but we don't care about it now, as this is enormous work that does not
have any end, and therefore does not make any sense spending time on this.

This layer should also implement search.

It only serves general information that is not copyrighted. Something like
universal truth. Something that just general knowledge and can't be subject to
copyright requirements or regional restrictions.

2. media-delivery
The layer that provides streamed data.

It has to implement rights service. It must ensure that that the user has
permissions under the current license to fetch that music.

It handles all finance, all payments.

Other components should know nothing about what users are charged. This should
lay entirely on media-delivery service.

3. (not sure the name of the service, I'll call it "core", for now)
Verifies user identity.

Provides information who the current user is, for all other services.

Tracks every event and keeps all statistics. Playback start, stop, finish,
search for a different song. All must go through this. This is the requirement.

4. decision-maker-service
Any separate layer that gets blinded statistics about all activities by the user,
and other users.

Can be used to generate recommendations.

5. ui apps
All possible implementations of web ui, or native apps, android or ios apps,
that implement playback on user devices and allow to control the playback,
search, requesting recommendations, or all functionality provided to the user.

Every action should be performed through the "core" services layer, so that
all activity is captured. This is the requirement.

Also, all forms of the app - web ui, native, phone app, watch app, or whatever
else - must provide same functionality.

Also, one more requirement. Every ui implementation, app, or whatever form,
must implement certain basic functions. The required functions are to
start/stop/pause playback, view the current queue, view history of past
songs played, allow to browse and search the entire collection.
