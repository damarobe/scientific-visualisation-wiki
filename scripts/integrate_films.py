"""Add original HTML films to the gallery, lectures, workshops and graph."""
import html
import json
from pathlib import Path

def integrate_films():
    docs = Path('docs')
    films = json.loads(Path('metadata/films.json').read_text(encoding='utf-8'))
    graph_path = docs/'assets/graph.js'
    graph = json.loads(graph_path.read_text(encoding='utf-8').removeprefix('const graph=').rstrip(';'))
    sections = {}
    folder = docs/'animations/films'
    folder.mkdir(exist_ok=True)
    for film in sorted(films, key=lambda x:(x['lecture'], x['title'])):
        key, title, lecture, tutorial = (film[k] for k in ('key','title','lecture','tutorial'))
        src = f'../../assets/films/{key}.html'
        (folder/f'{key}.md').write_text(
            f'# {title}\n\n[Lecture {lecture}](../../lectures/l{lecture}.md) · '
            f'[Related interactive tutorial](../../tutorials/workshops/{tutorial}.md) · '
            f'[Open standalone player]({src})\n\n'
            f'<iframe src="{src}" title="{html.escape(title,quote=True)}" loading="lazy" allowfullscreen style="width:100%;height:78vh;border:0"></iframe>\n',
            encoding='utf-8')
        for page, target in [(docs/'animations/index.md',f'films/{key}.md'),
                             (docs/f'lectures/l{lecture}.md',f'../animations/films/{key}.md'),
                             (docs/f'tutorials/workshops/{tutorial}.md',f'../../animations/films/{key}.md')]:
            sections.setdefault(page,[]).append(f'- [{title}]({target})')
        node = 'film-'+key
        graph['nodes'].append(dict(id=node,label=title,url=f'../animations/films/{key}.html',kind='Film'))
        graph['edges'].extend([[f'l{lecture}',node,'illustrated by'],['workshop-'+tutorial,node,'related film']])
    for page, links in sections.items():
        content=page.read_text(encoding='utf-8')
        section='## Course films\n\n'+'\n'.join(links)+'\n'
        if page==docs/'animations/index.md':
            first,rest=content.split('\n',1)
            content=first+'\n\n'+section+'\n## Animated experiments\n'+rest
        else:content+='\n\n'+section
        page.write_text(content,encoding='utf-8')
    with (docs/'index.md').open('a',encoding='utf-8') as out:
        out.write('\n\n[Browse the 20 course films](animations/index.md#course-films)\n')
    graph_path.write_text('const graph='+json.dumps(graph)+';',encoding='utf-8')
    Path('metadata/lecture-relations.json').write_text(json.dumps(graph['edges'],indent=2),encoding='utf-8')
