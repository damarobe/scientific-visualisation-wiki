"""Generate navigation and embedded editions from the instructor's original HTML."""
import html
import json
import re
from pathlib import Path

# Ordered lecture links and associated encyclopedia anchors.
topics = {
    'bertin': ([2], 'visual-variable'),
    'gestalt': ([2], 'proximity'),
    'colormaps': ([4], 'diverging-scale'),
    'bigdata': ([5], 'binning'),
    'lod': ([5,7], 'level-of-detail'),
    'scalability': ([5], 'level-of-detail'),
    'overplotting': ([5,8], 'overplotting'),
    'squashing': ([5,3], 'aggregation'),
    'spatiotemporal': ([5,3,6], 'aggregation'),
    'animation': ([6], 'object-constancy'),
    'multidim': ([7], 'parallel-coordinates'),
    'periodic': ([7,4], 'cyclic-scale'),
    'timeseries': ([7,5], 'extrema-envelope'),
    'uncertainty': ([7,1], 'reading-task'),
    'antipatterns': ([8], 'baseline'),
}

def append(path, text):
    with path.open('a', encoding='utf-8') as out:
        out.write('\n\n'+text+'\n')

def integrate():
    docs=Path('docs')
    folder=docs/'tutorials'/'workshops'
    folder.mkdir(exist_ok=True)
    rows=[]
    graph_file=docs/'assets/graph.js'
    graph=json.loads(graph_file.read_text(encoding='utf-8').removeprefix('const graph=').rstrip(';'))
    for key,(lectures,concept) in topics.items():
        name=key+'-tutorial.html'
        source=(docs/'assets'/'teaching'/name).read_text(encoding='utf-8')
        title=html.unescape(re.search(r'<title>(.*?) — ',source)[1])
        headings=[html.unescape(re.sub('<[^>]*>','',s)) for s in re.findall(r'<span class="n">\d+</span>(.*?)</h[23]>',source,re.S)]
        links=', '.join(f'[Lecture {i}](../../lectures/l{i}.md)' for i in lectures)
        src='../../assets/teaching/'+name
        content=f'# {title}\n\n{links} · [Concept entry](../../concepts/index.md#{concept})\n\n[Open the full-screen tutorial]({src})\n\n<iframe title="{html.escape(title,quote=True)}" src="{src}" loading="lazy" style="width:100%;height:78vh;border:1px solid #718a91"></iframe>\n\n## Topics in this tutorial\n\n'
        (folder/(key+'.md')).write_text(content+'\n'.join('- '+s for s in headings)+'\n',encoding='utf-8')
        entry=f'[{title}](../tutorials/workshops/{key}.md)'
        rows.append((key,title,lectures,entry))
        node='workshop-'+key
        graph['nodes'].append(dict(id=node,label=title,url=f'../tutorials/workshops/{key}.html',kind='Tutorial'))
        graph['edges'].extend([[f'l{i}',node,'practised in'] for i in lectures]+[[concept,node,'explored in']])
    glossary=docs/'concepts/index.md'
    sections=glossary.read_text(encoding='utf-8').split('\n## ')
    for ix,section in enumerate(sections):
        anchor=re.search(r'\{#([^}]+)\}',section.splitlines()[0])
        if anchor:
            activities=[r[3] for r in rows if topics[r[0]][1]==anchor[1]]
            if activities:sections[ix]=section.rstrip()+'\n\n**Interactive tutorials.** '+', '.join(activities)+'\n'
    glossary.write_text('\n## '.join(sections),encoding='utf-8')
    listing='## Interactive teaching tutorials\n\n'+'\n'.join('- '+row[3] for row in rows)
    for section in ['tutorials','animations']:
        append(docs/section/'index.md',listing)
    for i in range(1,9):
        entries=[r[3] for r in rows if i in r[2]]
        if entries:append(docs/'lectures'/f'l{i}.md','## Interactive teaching tutorials\n\n'+'\n'.join('- '+e for e in entries))
    append(docs/'index.md','[Explore the 15 interactive teaching tutorials](tutorials/index.md#interactive-teaching-tutorials)')
    graph_file.write_text('const graph='+json.dumps(graph)+';',encoding='utf-8')
    Path('metadata/lecture-relations.json').write_text(json.dumps(graph['edges'],indent=2),encoding='utf-8')
