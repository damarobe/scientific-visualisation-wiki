"""Generate Markdown, graph, linked exercise bank and source audit."""
from pathlib import Path
import json,re,html
from urllib.parse import quote
D=Path('docs')
def write(f,s):f.parent.mkdir(parents=True,exist_ok=True);f.write_text(s,encoding='utf-8')
def esc(s):return html.escape(s,quote=True)
units=[]
for chunk in Path('metadata/course.txt').read_text(encoding='utf-8').strip().split('\n---\n'):
 lines=chunk.splitlines();units.append(dict(title=lines[0],parts=[x.split('|') for x in lines[1:-4]],terms=[x.split('|') for x in lines[-4:-2]],related=list(map(int,lines[-2].split(','))),lab=lines[-1].split('|')))
def slug(s):return s.lower().replace(' ','-')
def link(i,base='../'):return f'[{units[i-1]["title"]}]({base}lectures/l{i}.md)'
con=[]; audit=[]; quiz=[]; labs=[]; nodes=[];edges=[]
extra=[('A talk lasts 10 minutes and questions take 5. How many minutes in total?','15','Add presentation and discussion time.'),('A circle radius triples. By what factor does its area increase?','9','Square the radius multiplier.'),('Groups of size 2 and 8 have means 5 and 10. Find the pooled mean.','9','Use (2×5 + 8×10)/10.'),('Normalize 25 on the interval [0,100].','0.25','Subtract the lower bound and divide by the range.'),('Bin counts are 4, 7 and 3. How many records were included?','14','Sum the three disjoint counts.'),('Interpolate from 10 to 30 at t=0.25.','15','Add one quarter of the displacement to 10.'),('What is the maximum of the window [1,9,2,4]?','9','Inspect all four observations before summarizing.'),('Bars for 50 and 60 start at 40. What is the longer-to-shorter length ratio?','2','Divide (60−40) by (50−40).')]
def form(key,q,answer,why,choices=None):
 control='<input required aria-label="Your answer">' if not choices else '<select required><option value="">Select an answer</option>'+''.join(f'<option>{esc(v)}</option>' for v in choices)+'</select>'
 return f'<form class="check" id="{key}" data-quiz="{esc(answer.lower())}" data-why="{esc(why)}"><label>{esc(q)} {control}</label> <button>Check</button> <output role="status"></output></form>'
for i,u in enumerate(units,1):
 inv=json.loads((D/f'slides/l{i}/inventory.json').read_text(encoding='utf-8'));pages=inv['pages'];title=u['title'];name,guide,q,a,b,why=u['lab'];related=[j for j in u['related'] if j!=i]
 nodes.append(dict(id=f'l{i}',label=title,url=f'../lectures/l{i}.html',kind='Lecture'))
 nodes.append(dict(id=f't{i}',label=name,url=f'../tutorials/l{i}.html',kind='Application'));edges.append([f'l{i}',f't{i}','applied in'])
 terms=[]
 for term,definition in u['terms']:
  k=slug(term);terms.append(f'[{term}](../concepts/index.md#{k})')
  con.append(dict(id=k,name=term,definition=definition,introduced=i,related=related,lab=i))
  nodes.append(dict(id=k,label=term,url='index.html#'+k,kind='Concept'));edges.extend([[f'l{i}',k,'introduces'],[k,f't{i}','practised in']])
 for j in related:edges.append([f'l{i}',f'l{j}','related'])
 chapter=f'# {title}\n\n**Lecture {i}** · '+ ' · '.join(terms)+'\n\n## Learning objectives\n\n'+''.join('- '+p[1]+'.\n' for p in u['parts'])+'\n**Preparation.** '+('Bring a quantitative figure from your research.' if i==1 else 'Review '+link(1 if i<=3 else 2)+'.')+'\n\nThe explanations and worked examples below are study notes. The linked slide ranges identify the corresponding lecture material.\n\n'
 for r,h,p in u['parts']:
  n=int(r.split('–')[0]);chapter+=f'## {h}\n\n{p}\n\n[Lecture {i}, slides {r}](../slides/l{i}/index.md#slide-{n})\n\n'
 case,example,algorithm,fig,reading=json.loads(Path('metadata/workshops.json').read_text(encoding='utf-8'))[i-1]
 chapter+=f'## Workshop · {case} {{#workshop-{i}}}\n\n{example}\n\n**Procedure.** {algorithm}\n\n![Lecture {i} slide {fig}](../slides/l{i}/{int(fig):03}.webp){{ loading=lazy }}\n\n**Figure {i}.1.** {reading} [Source and transcription](../slides/l{i}/index.md#slide-{fig})\n\n'
 chapter+=f'## Guided experiment\n\n{guide}\n\n<viz-lab data-id="{i}"></viz-lab>\n\n[Experiment guide and knowledge check](../tutorials/l{i}.md)\n\n## Takeaway and self-assessment\n\n{why} Explain which assumption makes this conclusion valid.\n\n[Check your understanding](../quizzes/index.md#unit-{i}) · [Review all {len(pages)} slides](../slides/l{i}/index.md) · [Further reading](../references.md)\n\n**Connections.** '+', '.join(link(j) for j in related)
 if i==7:chapter+='\n\n[Explore the linked planar and 3D projections](../tutorials/projection.md)'
 if i==6:chapter+=r'\n\n## Linear interpolation {#eq-interpolation}\n\n\[p(t)=(1-t)p_0+t p_1,\quad 0\le t\le 1.\]'.replace(r'\n','\n')
 if i==3:chapter+='\n\n## Transformation order\n\n<pre class="course-flow">flowchart TD\nA[Raw records] --> B[Filter]\nB --> C[Group records]\nC --> D[Compute statistics]\nB --> E[Inspect individual records]</pre>'
 write(D/f'lectures/l{i}.md',chapter)
 slide=f'# Lecture {i} slide edition\n\n[Return to chapter](../../lectures/l{i}.md). Select a transcription to inspect or open a figure at full resolution. OCR and graphical notation require comparison with the source image.\n\n'
 for p in pages:
  n=p['n'];img=p['image'];txt=p['text'];txt+=('\n\nNative PDF text:\n'+p['native'] if p.get('native') else '');label=next((x.strip() for x in txt.splitlines() if x.strip()),'Visual example')[:95]
  slide+=f'## Slide {n} {{#slide-{n}}}\n\n<a href="{img}"><img loading="lazy" src="{img}" width="1152" alt="Lecture {i}, slide {n}: {esc(label)}"></a>\n\n<details><summary>{esc(p["mode"])}</summary><pre class="source">{esc(txt) or "Visual-only slide. Lecturer review required."}</pre></details>\n\n'
 write(D/f'slides/l{i}/index.md',slide)
 checks=[form(f'u{i}a',q,a,why,[a,b] if i%2 else [b,a]),form(f'u{i}b',*extra[i-1]),form(f'u{i}c','Which concept matches this definition? '+u['terms'][1][1],u['terms'][1][0],u['terms'][1][1],[t[0] for t in u['terms']])]
 quiz.append(f'## {title} {{#unit-{i}}}\n\n'+'\n\n'.join(checks)+f'\n\n[Review lecture](../lectures/l{i}.md)')
 write(D/f'tutorials/l{i}.md',f'# {name}\n\n**Objective.** {u["parts"][0][1]}.\n\n{guide}\n\n<viz-lab data-id="{i}"></viz-lab>\n\n**Experiment.** Compare steps 1, 6 and 12. Record one quantity that changes and one that stays fixed. Explain the mechanism using '+terms[0]+'. All observations in this demonstration are synthetic.\n\n'+checks[0]+'\n\n[Theory and slide evidence](../lectures/l'+str(i)+'.md)')
 labs.append(f'- [{name}](../tutorials/l{i}.md) — {guide}')
 audit.append(f'| {i} | {len(pages)} | {sum("OCR" in p["mode"] for p in pages)} | [Slide edition](slides/l{i}/index.md) |')
write(D/'quizzes/index.md','# Assessment studio\n\nAnswer, inspect the explanation and retry. Numerical answers use decimal notation.\n\n'+'\n\n'.join(quiz))
write(D/'tutorials/index.md','# Guided experiments\n\n'+'\n'.join(labs))
write(D/'animations/index.md','# Animation gallery\n\nOpen an experiment and choose **Play** to animate its parameter sweep. **Step forward** advances one state.\n\n'+'\n'.join(labs))
for i,term,definition,example,related in json.loads(Path('metadata/additional-concepts.json').read_text(encoding='utf-8')):
 k=slug(term);con.append(dict(id=k,name=term,definition=definition+' **Example.** '+example,introduced=i,related=related,lab=i))
 nodes.append(dict(id=k,label=term,url='index.html#'+k,kind='Concept'));edges.extend([[f'l{i}',k,'introduces'],[k,f't{i}','study alongside']])
for c in con:
 for j in c['related']:edges.append([c['id'],f'l{j}','connects to'])
write(D/'concepts/index.md' ,'# Concept encyclopedia\n\n[Explore the course graph](graph.md)\n\n'+'\n\n'.join(f'## {c["name"]} {{#{c["id"]}}}\n\n{c["definition"]}\n\n**Introduced in** {link(c["introduced"])}. **Explore alongside** '+', '.join(link(j) for j in c['related'])+f'. [Experiment](../tutorials/l{c["lab"]}.md).' for c in con))
write(Path('metadata/concepts.json'),json.dumps(con,indent=2));write(Path('metadata/lecture-relations.json'),json.dumps(edges,indent=2))
for i in range(2,9):
 prerequisite=1 if i<=3 else 2
 edges.append([f'l{prerequisite}',f'l{i}','prepares for'])
for i,title in [(3,'Weighted rollup'),(4,'Linear normalization'),(5,'Histogram accumulation'),(6,'Linear interpolation'),(7,'Principal component projection')]:
 key=f'algorithm-{i}'
 nodes.append(dict(id=key,label=title,url=f'../lectures/l{i}.html'+('#workshop-'+str(i) if i in (4,5,7) else '#'+('follow-the-transformation-pipeline' if i==3 else 'eq-interpolation')),kind='Algorithm'))
 edges.extend([[f'l{i}',key,'explains'],[key,f't{i}','study alongside']])
write(Path('metadata/lecture-relations.json'),json.dumps(edges,indent=2))
write(D/'assets/graph.js','const graph='+json.dumps(dict(nodes=nodes,edges=edges))+';')
write(D/'audit.md','# Source inventory\n\n| Lecture | Slides | OCR transcriptions | Original rendering |\n|---|---:|---:|---|\n'+'\n'.join(audit)+'\n\n**Lecturer review.** Lecture 1 slide 10 gives an October 2025 meeting alongside January 2027 deadlines on slide 5. Confirm current dates in Moodle. Lecture 6 examples preserve the PDF frame only. OCR may scramble columns, subscripts and graphical labels. Consult the linked image for layout and notation. Review third-party slide illustrations before public distribution.')
write(D/'index.md','# Scientific Visualisation\n\n<div class="hero"><strong>T120D102</strong><h2>Design a figure that answers a scientific question.</h2><p>Prof. Robertas Damaševičius · Kaunas University of Technology</p></div>\n\nAn English-language study companion for doctoral researchers preparing quantitative figures, interactive views and scientific animations. Bring a research question, a small dataset and familiarity with descriptive statistics.\n\n## Study route\n\nRead a chapter, predict the outcome of its experiment, then test your prediction and complete the checks. Use the slide edition to examine the original evidence.\n\n'+'\n'.join(f'{i}. '+link(i,'') for i in range(1,9))+'\n\n## Your progress\n\n<span id="progress"></span>\n\n[Assessment studio](quizzes/index.md) · [Course graph](concepts/graph.md) · [Coding exercise](notebooks/index.md) · [Syllabus and outcomes](syllabus.md)')

from integrate_tutorials import integrate
integrate()
from integrate_films import integrate_films
integrate_films()
