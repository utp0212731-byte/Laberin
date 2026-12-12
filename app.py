from flask import Flask, request, jsonify, render_template_string
import time
app=Flask(__name__)
@app.get('/')
def home(): return render_template_string(HTML)
import heapq

def astar(start,goal,walls):
    h=lambda p:abs(p//10-goal//10)+abs(p%10-goal%10)
    q=[(h(start),0,start)]; g={start:0}; parent={}; seen=[]; closed=set()
    while q:
        _,cost,u=heapq.heappop(q)
        if u in closed: continue
        closed.add(u); seen.append(u)
        if u==goal:
            path=[u]
            while u in parent: u=parent[u]; path.append(u)
            return path[::-1],seen
        r,c=divmod(u,10)
        for dr,dc in [(1,0),(-1,0),(0,1),(0,-1)]:
            nr,nc=r+dr,c+dc; v=nr*10+nc
            if 0<=nr<7 and 0<=nc<10 and v not in walls and cost+1<g.get(v,float('inf')):
                g[v]=cost+1; parent[v]=u; heapq.heappush(q,(cost+1+h(v),cost+1,v))
    return [],seen
@app.post('/solve')
def solve():
    d=request.get_json(); t=time.perf_counter(); path,seen=astar(int(d['start']),int(d['goal']),set(d['walls']))
    return jsonify(path=path,seen=seen,ms=round((time.perf_counter()-t)*1000,3))

HTML='<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Smart Warehouse AI</title><style>*{box-sizing:border-box}body{font:16px system-ui;background:#101827;color:#e2e8f0;max-width:1000px;margin:20px auto;padding:20px}h1{color:#7dd3fc}button{padding:12px;border:1px solid #475569;border-radius:8px;background:#334155;color:white;cursor:pointer}button:hover,button.active{background:#2563eb}section{background:#1e293b;padding:20px;border-radius:12px;margin:15px 0}.tools{display:flex;gap:8px;flex-wrap:wrap}.grid{display:grid;grid-template-columns:repeat(10,minmax(0,1fr));gap:4px;margin-top:15px}.grid button{padding:0;aspect-ratio:1;font-size:clamp(12px,3vw,26px)}#hint{color:#7dd3fc}small{color:#94a3b8}</style><h1>Smart Warehouse AI</h1><p>Robot de almacén · Búsqueda heurística A*</p><section><div class="tools"><button id="start" onclick="modeSet(\'start\')">🤖 Elegir inicio</button><button id="goal" onclick="modeSet(\'goal\')">📦 Elegir destino</button><button id="wall" onclick="modeSet(\'wall\')">🧱 Obstáculos</button><button onclick="run()" style="background:#15803d">▶ Iniciar recorrido</button><button onclick="reset()">↻ Reiniciar</button></div><p id="hint" aria-live="polite"></p><p id="coords"></p><div id="grid" class="grid"></div><p>🤖 Robot · 📦 Destino · Gris claro: obstáculo · Azul: explorado · Verde: ruta</p></section><section id="stats" aria-live="polite">Listo para buscar.</section><script>\nlet start=0,goal=69,walls=new Set([12,13,14,16,17,22,23,24,26,27,42,43,44,46,47,52,53,54,56,57]),path=[],seen=[],robot=start,version=0,mode=\'start\';const grid=document.getElementById(\'grid\'),stats=document.getElementById(\'stats\');const pos=i=>`Fila ${Math.floor(i/10)+1}, columna ${i%10+1}`;\nfunction modeSet(m){mode=m;for(const k of [\'start\',\'goal\',\'wall\']){let b=document.getElementById(k);b.classList.toggle(\'active\',k===m);b.setAttribute(\'aria-pressed\',k===m)}document.getElementById(\'hint\').textContent={start:\'Selecciona una casilla libre para colocar el robot.\',goal:\'Selecciona una casilla libre para colocar el destino.\',wall:\'Pulsa una casilla para agregar o quitar un obstáculo.\'}[m]}\nfunction draw(){document.getElementById(\'coords\').textContent=`Inicio: ${pos(start)} | Destino: ${pos(goal)}`;grid.innerHTML=\'\';for(let i=0;i<70;i++){let b=document.createElement(\'button\');b.style.background=walls.has(i)?\'#64748b\':path.includes(i)?\'#15803d\':seen.includes(i)?\'#0369a1\':\'#334155\';b.textContent=i===robot?\'🤖\':i===goal?\'📦\':i===start?\'🚩\':walls.has(i)?\'▧\':\'\';b.title=pos(i);b.setAttribute(\'aria-label\',pos(i)+\' \'+b.textContent);b.onclick=()=>{if((mode===\'start\'&&(i===goal||walls.has(i)))||(mode===\'goal\'&&(i===start||walls.has(i)))||(mode===\'wall\'&&(i===start||i===goal))){stats.textContent=\'Selecciona otra casilla: esta posición está ocupada.\';return}version++;if(mode===\'start\'){start=i;modeSet(\'goal\')}else if(mode===\'goal\'){goal=i}else{walls.has(i)?walls.delete(i):walls.add(i)}path=[];seen=[];robot=start;stats.textContent=\'Mapa actualizado. Puedes iniciar el recorrido.\';draw()};grid.append(b)}}\nfunction reset(){location.reload()}async function run(){let v=++version;robot=start;path=[];seen=[];stats.textContent=\'Calculando ruta...\';draw();try{let r=await fetch(\'/solve\',{method:\'POST\',headers:{\'Content-Type\':\'application/json\'},body:JSON.stringify({start,goal,walls:[...walls]})});if(!r.ok)throw Error();let d=await r.json();if(v!==version)return;seen=d.seen;path=d.path;let result=`Distancia: ${path.length?path.length-1:\'Sin ruta\'} | Nodos explorados: ${seen.length} | Tiempo: ${d.ms} ms`;stats.textContent=path.length?\'Robot en movimiento | \'+result:\'No existe una ruta disponible | \'+result;draw();for(let p of path){await new Promise(r=>setTimeout(r,160));if(v!==version)return;robot=p;draw()}if(path.length)stats.textContent=\'Destino alcanzado | \'+result}catch(e){if(v===version)stats.textContent=\'Error de conexión\'}}modeSet(\'start\');draw();</script></html>'
if __name__=="__main__": app.run(port=5000)
