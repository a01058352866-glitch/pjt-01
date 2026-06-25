import json
from pprint import pprint


def movie_info(movie, genres):
            
    result = {
            'genres' : movie['genres'],
            'id' : movie['id'],
            'overview' : movie['overview'],
            'poster_path' : movie['poster_path'],
            'revenue' : movie['revenue'],
            'title' : movie['title']
    }
    # for i in range(len(movie['genres'])):
    #     for j in range(len(genres)):
    #         if result['genre_ids'][i] == genres[j]:
    #             result['genre_ids'] = genres['name']
    # result['genre_ids'] = [28, 80, 53]
    for i in range(len(result['genres'])):
        id = result['genres'][i]
        for j in range(len(genres)):
            if id == genres[j]['id']:
                result['genres'][i] = genres[j]['name']
            else:
                pass
            
    return result

# 아래의 코드는 수정하지 않습니다.
if __name__ == '__main__':
    from pathlib import Path

    current_dir = Path(__file__).resolve().parent

    movie_json = open(current_dir / 'data' / 'movie.json', 'r', encoding='utf-8')
    movie = json.load(movie_json)

    genres_json = open(current_dir / 'data' / 'genres.json', 'r', encoding='utf-8')
    genres = json.load(genres_json)

    pprint(movie_info(movie, genres))
