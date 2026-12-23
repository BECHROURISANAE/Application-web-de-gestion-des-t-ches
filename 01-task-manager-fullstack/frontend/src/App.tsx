import {useEffect,useState,FormEvent} from "react";
type Task={id:number;title:string;description:string;status:"todo"|"doing"|"done"};
const API="http://localhost:8000/api/tasks/";
export default function App(){
 const [tasks,setTasks]=useState<Task[]>([]),[title,setTitle]=useState(""),[description,setDescription]=useState(""),[search,setSearch]=useState(""),[error,setError]=useState("");
 async function load(){try{const r=await fetch(API+"?search="+encodeURIComponent(search));if(!r.ok)throw Error();setTasks(await r.json());setError("")}catch{setError("API inaccessible : vérifiez que le backend est lancé.")}}
 useEffect(()=>{void load()},[search]);
 async function create(e:FormEvent){e.preventDefault();const r=await fetch(API,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({title,description,status:"todo"})});if(r.ok){setTitle("");setDescription("");void load()}else setError("Création impossible : vérifiez le titre.")}
 async function change(t:Task,status:Task["status"]){await fetch(API+t.id+"/",{method:"PATCH",headers:{"Content-Type":"application/json"},body:JSON.stringify({status})});void load()}
 async function remove(id:number){await fetch(API+id+"/",{method:"DELETE"});void load()}
 return <main><header><span>ORGANISATION PERSONNELLE</span><h1>Mes tâches</h1><p>Planifiez, suivez et terminez vos tâches.</p></header>
 <section><h2>Nouvelle tâche</h2><form onSubmit={create}><input required minLength={3} value={title} onChange={e=>setTitle(e.target.value)} placeholder="Titre de la tâche"/><input value={description} onChange={e=>setDescription(e.target.value)} placeholder="Description"/><button>Ajouter</button></form></section>
 <section><div className="listhead"><h2>Liste des tâches ({tasks.length})</h2><input value={search} onChange={e=>setSearch(e.target.value)} placeholder="Rechercher"/></div>{error&&<p className="error">{error}</p>}{tasks.map(t=><article key={t.id}><div><b>{t.title}</b><p>{t.description}</p></div><select value={t.status} onChange={e=>change(t,e.target.value as Task["status"])}><option value="todo">À faire</option><option value="doing">En cours</option><option value="done">Terminée</option></select><button className="delete" onClick={()=>remove(t.id)}>Supprimer</button></article>)}{!tasks.length&&!error&&<p>Aucune tâche.</p>}</section></main>
}
