import { defineStore } from 'pinia'
import { ref, shallowRef, computed } from 'vue'
import axios from 'axios'
export const num=n=>Math.round(n).toLocaleString('ko-KR')
export const money=n=>num(n/10000)
export const median=values=>{
  const a=values.slice().sort((a,b)=>a-b), mid=Math.floor(a.length/2)
  return a.length?(a[mid]+a[Math.floor((a.length-1)/2)])/2:0
}
export const useJobs=defineStore('jobs',()=>{
  const jobs=shallowRef([]), field=ref(''), years=ref(''), q=ref(''), savedOnly=ref(false)
  const saved=ref(JSON.parse(localStorage.getItem('jobscope.saved')||'[]'))
  const status=ref('loading'), provider=ref(''), chart=ref(null)
  async function load(){
    status.value='loading'
    try{
      jobs.value=(await axios.get('/api/jobs')).data
      provider.value=(await axios.get('/api/config')).data.provider
      status.value='ok'
    }catch{status.value='error'}
  }
  const index=computed(()=>Object.fromEntries(jobs.value.map(j=>[j.id,j])))
  const fields=computed(()=>[...new Set(jobs.value.map(j=>j.field))].sort())
  const rows=computed(()=>{
    const text=q.value.trim().toLowerCase()
    return jobs.value.filter(j=>(!field.value||j.field===field.value)
      &&(years.value===''||j.years<=Number(years.value))
      &&(!savedOnly.value||saved.value.includes(j.id))
      &&(j.title+' '+j.company).toLowerCase().includes(text))
  })
  function toggle(id){
    saved.value=saved.value.includes(id)?saved.value.filter(v=>v!==id):[id,...saved.value]
    localStorage.setItem('jobscope.saved',JSON.stringify(saved.value))
  }
  function reset(){q.value=field.value=years.value='';savedOnly.value=false}
  return {jobs,field,years,q,savedOnly,saved,status,provider,chart,load,index,fields,rows,toggle,reset}
})
