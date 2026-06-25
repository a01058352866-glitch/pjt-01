import json
from pprint import pprint

def movies_info(movies, genres):
    result_movies = []


    for movie in movies:

        genre_names = []
     
        for gid in movie.get('genre_ids', []):
            for genre in genres:
                if genre.get('id') == gid:
                    genre_names += [genre.get('name')]

        movie_dict = {
            'genres': genre_names,
            'id': movie.get('id'),
            'overview': movie.get('overview'),
            'poster_path': movie.get('poster_path'),
            'revenue': movie.get('revenue'),
            'title': movie.get('title')
        }
        result_movies += [movie_dict]

    return result_movies

# 아래의 코드는 수정하지 않습니다.
if __name__ == '__main__':
    from pathlib import Path

    current_dir = Path(__file__).resolve().parent

    movies_json = open(current_dir / 'data' / 'movies.json', 'r', encoding='utf-8')
    movies = json.load(movies_json)

    genres_json = open(current_dir / 'data' / 'genres.json', 'r', encoding='utf-8')
    genres = json.load(genres_json)

    pprint(movies_info(movies, genres))