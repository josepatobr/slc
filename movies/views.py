import os

import ffmpeg
from django.conf import settings
from django.shortcuts import get_object_or_404, render

from .models import Movies, Series, Episode


def movie(request, movie_id):
    movie_obj = get_object_or_404(Movies, id=movie_id)
    recomendados = Movies.objects.order_by("?")[:5]

    context = {
        "movie": movie_obj,
        "recomendados": recomendados,
    }
    return render(request, "movie.html", context)


def serie(request, serie_id):
    serie_obj = get_object_or_404(Series, id=serie_id)
    episodios = Episode.objects.filter(series_id=serie_id)
    temporadas = range(1, serie_obj.season_all + 1)

    contexto = {"serie": serie_obj, "episodios": episodios, "temporadas": temporadas}
    return render(request, "serie.html", contexto)


def episodio(request, episodio_id):
    ep_obj = get_object_or_404(Episode, id=episodio_id)
    serie_obj = get_object_or_404(Series)

    episodios = Episode.objects.filter(series=ep_obj.series)

    contexto = {"serie": serie_obj, "episodio": ep_obj, "episodios": episodios}
    return render(request, "episodio.html", contexto)


def chuncks(movie_id=None, episodio_id=None):
    if movie_id:
        arq = get_object_or_404(Movies, id=movie_id)
        input_path = arq.file_movie.path

        output_dir = os.path.join(settings.MEDIA_ROOT, f"titles_{movie_id}", "hls")
        os.makedirs(output_dir, exist_ok=True)

        output_playlist = os.path.join(output_dir, "playlist.m3u8")
        arq.hls_playlist = f"titles_{movie_id}/hls/playlist.m3u8"

    elif episodio_id:
        arq = get_object_or_404(Episode, id=episodio_id)
        input_path = arq.file_episode.path

        title_id = arq.series.id
        output_dir = os.path.join(
            settings.MEDIA_ROOT,
            f"titles_{title_id}",
            f"season_{arq.season_number}",
            f"ep_{arq.episode_number}",
            "hls",
        )
        os.makedirs(output_dir, exist_ok=True)

        output_playlist = os.path.join(output_dir, "playlist.m3u8")
        arq.hls_playlist = f"titles_{title_id}/season_{arq.season_number}/ep_{arq.episode_number}/hls/playlist.m3u8"
    else:
        print("Erro: Nenhum ID fornecido.")
        return

    try:
        (
            ffmpeg.input(input_path)
            .output(
                output_playlist,
                format="hls",
                hls_time=10,
                hls_list_size=0,
                vcodec="libx264",
                acodec="aac",
                g=48,
                **{"force_key_frames": "expr:gte(t,n_forced*2)"},
                hls_flags="independent_segments",
                preset="fast",
            )
            .run(overwrite_output=True)
        )

        arq.save()
        print("Chunks feitos e salvos com sucesso!")
    except ffmpeg.Error as e:
        print(f"Erro no FFmpeg: {e.stderr.decode()}")
