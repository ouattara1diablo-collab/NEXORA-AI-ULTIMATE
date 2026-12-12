"use client";
import {useEffect,useState} from "react";
import {Activity,Box,BrainCircuit,Download,Gamepad2,Globe2,Layers3,Loader2,Smartphone,Sparkles,WandSparkles} from "lucide-react";
const API=process.env.NEXT_PUBLIC_API_URL||"http://localhost:8000";
type Project={id:string;name:string;prompt:string;genre:string;dimension:string;status:string};
export default function Home(){
 const[name,setName]=useState("My First Adventure");
 const[prompt,setPrompt]=useState("Create a colorful 2D adventure platform game with platforms, collectibles, enemies and a goal at the end of the level.");
 const[dimension,setDimension]=useState("2d"),[projects,setProjects]=useState<Project[]>([]);
 const[busy,setBusy]=useState(false),[notice,setNotice]=useState("Studio ready. Describe your game.");
 const[builds,setBuilds]=useState<Record<string,string>>({});
 async function refresh(){try{const r=await fetch(`${API}/api/projects`);if(r.ok)setProjects(await r.json())}catch{}}
 useEffect(()=>{refresh()},[]);
 async function generate(){setBusy(true);setNotice("Creating project...");try{
  const r=await fetch(`${API}/api/projects`,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({name,prompt,genre:"adventure",dimension})});
  const d=await r.json();if(!r.ok)throw new Error(d.detail||"Generation failed");
  setNotice(`Project ${d.id} created. ${d.message}`);await refresh();
 }catch(e){setNotice(`API error: ${e instanceof Error?e.message:"unavailable"}. Start the backend and check API URL.`)}finally{setBusy(false)}}
 async function build(id:string){setBuilds(v=>({...v,[id]:"Requesting Android build..."}));try{
  const r=await fetch(`${API}/api/projects/${id}/builds`,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({platform:"android"})});
  const d=await r.json();setBuilds(v=>({...v,[id]:d.message+(d.download_url?` — ${API}${d.download_url}`:"")}));
 }catch{setBuilds(v=>({...v,[id]:"Could not contact build server."}))}}
 return <main className="shell">
  <header className="top"><div className="brand"><span>◈</span> NEXORA AI</div><div className="online"><Activity size={12} style={{display:"inline",marginRight:6}}/> SYSTEM ONLINE</div></header>
  <section className="hero"><div className="eyebrow">ULTIMATE GAME CREATION PLATFORM</div><h1>Imagine it.<br/><span style={{color:"var(--cyan)"}}>Build the universe.</span></h1><p>Your AI-assisted game studio. Turn a concept into a project, refine it, test it and prepare an Android build.</p></section>
  <div className="layout"><section className="panel"><h2><WandSparkles size={17} style={{display:"inline",color:"var(--cyan)",marginRight:9}}/> CREATE A NEW WORLD</h2>
   <label className="hint">PROJECT NAME</label><input className="field" value={name} onChange={e=>setName(e.target.value)} style={{margin:"7px 0 16px"}}/>
   <label className="hint">DESCRIBE YOUR GAME</label><textarea className="field" value={prompt} onChange={e=>setPrompt(e.target.value)} style={{marginTop:7}}/>
   <div className="row"><select className="field" value={dimension} onChange={e=>setDimension(e.target.value)}><option value="2d">2D Adventure</option><option value="3d">3D template (not implemented yet)</option></select><button className="btn" onClick={generate} disabled={busy||prompt.length<10}>{busy?<><Loader2 size={15}/> Creating...</>:<><Sparkles size={15} style={{display:"inline",marginRight:7}}/>GENERATE PROJECT</>}</button></div>
   <div className="notice">{notice}</div><p className="hint">Prototype mode currently generates a starter Godot 2D platformer. Complete AI world and asset generation requires connecting providers and pipelines.</p>
  </section><aside className="panel"><h2>STUDIO MODULES</h2><div className="tiles">
   <div className="tile"><Box color="#48dfff"/><b>2D / 3D CORE</b><small>Game templates</small></div><div className="tile"><BrainCircuit color="#a88aff"/><b>AI DIRECTOR</b><small>Prompt planning</small></div>
   <div className="tile"><Layers3 color="#48dfff"/><b>ASSET LAB</b><small>Art pipeline</small></div><div className="tile"><Gamepad2 color="#a88aff"/><b>PLAYTEST</b><small>Preview workflow</small></div>
   <div className="tile"><Globe2 color="#48dfff"/><b>MULTI ENGINE</b><small>Godot first</small></div><div className="tile"><Smartphone color="#a88aff"/><b>APK BUILDER</b><small>Android export</small></div>
  </div></aside></div>
  <section className="panel" style={{marginTop:18}}><h2><Gamepad2 size={17} style={{display:"inline",color:"var(--cyan)",marginRight:9}}/> MY PROJECTS</h2>
   {projects.length===0?<p className="hint">No projects yet. Create your first game above.</p>:projects.map(p=><div className="project" key={p.id}><div style={{display:"flex",justifyContent:"space-between",gap:12,alignItems:"center"}}><div><b>{p.name}</b><div className="hint">{p.dimension.toUpperCase()} · {p.genre} · ID {p.id}</div></div><span className="status">{p.status}</span></div><div className="row"><button className="btn secondary" onClick={()=>build(p.id)}><Download size={14} style={{display:"inline",marginRight:7}}/>BUILD ANDROID APK</button></div>{builds[p.id]&&<div className="notice">{builds[p.id]}</div>}</div>)}
  </section><footer className="footer">NEXORA AI ULTIMATE · CREATE BEYOND LIMITS</footer>
 </main>
}
