from radarr_client import radarr_client
from plexapi.myplex import PlexServer, NotFound
import os
import ssl

RATING_CUTOFF = 7.0
# DRY_RUN=1 lists what would be removed and changes nothing.
DRY_RUN = os.environ.get('DRY_RUN', '').lower() in ('1', 'true', 'yes')

def env(name, default=None):
    value = os.environ.get(name, default)
    if not value:
        raise SystemExit(f'missing required environment variable {name}')
    return value

def patch_ssl():
    ssl.match_hostname = lambda cert, hostname: True

def remove_watched_movies(plex:PlexServer, radarr:radarr_client):

    radarr_movies = radarr.get_movies()
    plex_movies = plex.library.section('Movies').search()

    watched_movies = list(
        filter(
            lambda x: x.isWatched and ( x.userRating == None or x.userRating < RATING_CUTOFF ), plex_movies
        )
    )

    if DRY_RUN:
        print(f'dry run: would remove {len(watched_movies)} movies')
        for watched_movie in watched_movies:
            print(f'  {watched_movie.title} ({watched_movie.year}) rating: {watched_movie.userRating}')
        return

    for watched_movie in watched_movies:

        watched_movie.tmdb_id = None
        for guid in watched_movie.guids:
            if guid.id[:4] == 'tmdb':
                watched_movie.tmdb_id = int(guid.id[7:])
                break
        
        if watched_movie.tmdb_id:
            if watched_movie.tmdb_id != None:
                for radarr_movie in radarr_movies:
                    if radarr_movie['tmdbId'] == watched_movie.tmdb_id:
                        radarr.delete_movie(radarr_movie['id'], addImportExclusion=True, deleteFiles=True)
                        print(f'removed {radarr_movie["title"]} from radarr')
                        break

        watched_movie.delete()
        print(f'removed {watched_movie.title} from plex')

        

def main():
    # Patch SSL
    patch_ssl()

    # Clients (configured through environment variables)
    radarr = radarr_client(env('RADARR_IP'),
                           env('RADARR_PORT', '7878'),
                           env('RADARR_API_PATH', '/api/v3'),
                           env('RADARR_API_KEY'))
    plex = PlexServer(env('PLEX_BASE_URL'), env('PLEX_TOKEN'))

    # Trim
    remove_watched_movies(plex, radarr)
    if DRY_RUN:
        return
    radarr.remove_deleted_movies_from_queue()
    radarr.search_for_missing_movies()
    

if __name__ == '__main__':
    main()
