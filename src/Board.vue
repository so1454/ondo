<script setup>
import {computed,ref} from 'vue'
import {useRoute,useRouter} from 'vue-router'
import {BriefcaseBusiness,Wallet,Users,Building2,ArrowRight,Download,Paperclip,ChartNoAxesColumn,Sparkles,ArrowUpRight,Layers,ChevronRight,Landmark,Gamepad2,HardHat,Factory,Monitor,Plane,Briefcase} from 'lucide-vue-next'
import {num,money,median,useJobs} from './jobs'
import Bars from './Bars.vue'
import Distribution from './Distribution.vue'
import Filters from './Filters.vue'
import axios from 'axios'
const s=useJobs(),route=useRoute(),router=useRouter(),home=route.path==='/'
const bars=ref(),hist=ref(),ai=ref(''),busy=ref(false)
const dataRows=computed(()=>home?s.jobs:s.rows)
const stats=computed(()=>{
  const a=dataRows.value, sectors={}, buckets={}
  let total=0
  for(const j of a){
    sectors[j.field]=(sectors[j.field]||0)+1
    const bin=Math.floor(j.salary/10000000)
    buckets[bin]=(buckets[bin]||0)+1
    total+=j.count
  }
  const keys=Object.keys(buckets).map(Number), dist=[]
  for(let i=Math.min(...keys);i<=Math.max(...keys);i++)dist.push([i*1000+'~',buckets[i]||0])
  return {groups:Object.entries(sectors).sort((a,b)=>b[1]-a[1]),dist,
    metrics:[[BriefcaseBusiness,'채용 공고',num(a.length),'건'],[Wallet,'연봉 중앙값',money(median(a.map(j=>j.salary))),'만원'],
      [Users,'평균 지원자',num(total/(a.length||1)),'명'],[Building2,'기업 수',num(new Set(a.map(j=>j.company)).size),'곳']]}
})
const icons={IT:Monitor,제조:Factory,금융:Landmark,게임:Gamepad2,건설:HardHat,항공:Plane}
const peak=computed(()=>stats.value.dist.reduce((a,b)=>b[1]>a[1]?b:a,['0',0]))
const focus=computed(()=>Number.parseInt(peak.value[0]))
function choose(name){s.reset();s.field=name;router.push('/items')}
const caption=i=>(i?'연봉 분포 (만원, 1천만원 간격)':'산업별 공고 수 (상위 6개)')+' · '+[home?'전체 산업':s.field||'전체 산업',home||s.years===''?'전체 경력':s.years+'년 이하',home?'':s.q.slice(0,50),!home&&s.savedOnly?'관심 공고':'',num(dataRows.value.length)+'건'].filter(Boolean).join(' · ')
function exportChart(i,attach){
  const chart=(i?hist:bars).value.png()
  if(attach){s.chart={chart,caption:caption(i)};router.push('/items');return}
  const a=document.createElement('a');a.href=chart;a.download=i?'salary.png':'industry.png';a.click()
}
async function analyze(){
  const snapshot=stats.value;busy.value=true
  try{
    const res=await axios.post('/api/ai/insight',{text:JSON.stringify({산업별공고수:snapshot.groups,연봉구간별건수_만원_천만원간격:snapshot.dist})})
    if(snapshot===stats.value)ai.value=res.data
  }catch{ai.value='AI 분석을 불러오지 못했어요. 기본 차트는 계속 이용할 수 있어요.'}
  finally{busy.value=false}
}
import {watch} from 'vue'
watch(stats,()=>ai.value='')
</script>
<template>
<section v-if="home" class="overview">
<div class="left">
<div class="row heading"><h2>채용 대시보드</h2><RouterLink to="/insights" @click="s.reset">상세 분석 <ArrowUpRight :size="16"/></RouterLink></div>
<div class="summary">
<RouterLink class="tile dark" @click="s.reset" to="/items">
<div class="row"><Briefcase :size="24"/><ArrowUpRight :size="20"/></div>
<div>전체 채용 공고<strong>{{num(s.jobs.length)}}<em>건</em></strong></div>
</RouterLink>
<div class="tile" v-for="([icon,label,value,unit],i) in stats.metrics.slice(1,3)" :key="i">
<span class="tile-icon"><component :is="icon" :size="20"/></span>
<div>{{label}}<strong>{{value}}<em>{{unit}}</em></strong></div>
</div></div>
<div class="row subheading"><h3>산업별 채용 현황</h3><RouterLink to="/items" @click="s.reset">전체 보기<ChevronRight :size="16"/></RouterLink></div>
<div class="sectors">
<div class="sector labels"><span>산업</span><span>공고 수</span><span>평균 연봉</span><span>공고 비중</span></div>
<button class="sector" v-for="([field,count],i) in stats.groups.slice(0,6)" :key="field" @click="choose(field)">
<span><component :is="icons[field]||Layers" :size="20"/>{{field}}</span>
<span>{{num(count)}}건</span><span>{{money(dataRows.filter(j=>j.field===field).reduce((n,j)=>n+j.salary,0)/count)}}만원</span>
<span><i><u :style="{width:count/stats.groups[0][1]*100+'%',background:i?'#d4d7e2':'#3867E8'}"></u></i>{{(Math.round(1000*count/dataRows.length)/10).toFixed(1)}}%</span>
</button></div>
</div>
<aside>
<div class="row"><h3>연봉 분포</h3><button class="plain" aria-label="연봉 분포 PNG 저장" title="PNG 저장" @click="exportChart(1,false)"><Download :size="20"/></button></div>
<div class="peak">가장 많은 연봉 구간<strong>{{num(focus)}} – {{num(focus+1000)}}<em>만원</em></strong><p>구간 내 공고 {{num(peak[1])}}건</p></div>
<div class="plot"><Distribution ref="hist" :data="stats.dist"/></div>
<p class="axis">연봉 (만원) · 공고 수 (건)</p>
<RouterLink class="ratio dark row" to="/insights" @click="s.reset"><div>최다 구간 비중<strong>{{num(peak[1])}} / {{num(dataRows.length)}}<em>건</em></strong></div><div class="donut" :style="{'--part':100*peak[1]/dataRows.length+'%'}"><span>{{(100*peak[1]/dataRows.length).toFixed(1)}}%</span></div></RouterLink>
</aside>
</section>
<template v-else>
<div class="row title"><h2>{{home?'채용 데이터 요약':'채용 대시보드'}}</h2>
<RouterLink v-if="home" to="/insights">상세 분석 <ArrowRight :size="16"/></RouterLink>
<Filters v-else/></div>
<div class="metrics">
<div v-for="([icon,label,value,unit],i) in stats.metrics" :key="label" class="box metric">
<span class="badge"><component :is="icon" :size="22"/></span><div>{{label}}<strong>{{!s.rows.length&&i===1?'—':value}}<em>{{unit}}</em></strong></div>
</div></div>
<div v-if="!s.rows.length" class="box empty">조건에 맞는 공고가 없어요. <button @click="s.reset">조건 초기화</button></div>
<template v-else>
<div class="charts">
<section class="box" v-for="(name,i) in ['산업별 공고 수','연봉 분포']" :key="name">
<div class="row"><h3>{{name}}</h3><div class="actions">
<button v-if="!home" title="게시글에 첨부" aria-label="게시글에 첨부" @click="exportChart(i,true)"><Paperclip :size="16"/></button>
<button title="PNG 저장" aria-label="PNG 저장" @click="exportChart(i,false)"><Download :size="17"/></button></div></div>
<p>{{i?'1,000만원 단위 · 공고 수(건)':'공고가 많은 상위 6개 산업 · 단위(건)'}}</p>
<div class="plot"><Distribution v-if="i" :ref="v=>hist=v" :data="stats.dist"/><Bars v-else :ref="v=>bars=v" :data="stats.groups.slice(0,6)"/></div>
</section></div>
<section class="box insight"><h3><ChartNoAxesColumn :size="20"/> 데이터 한 줄 요약</h3>
<p>선택한 공고 중 {{stats.groups[0][0]}} 분야가 {{num(stats.groups[0][1])}}건으로 {{(stats.groups[0][1]/s.rows.length*100).toFixed(1)}}%를 차지해요. 요구 경력의 중앙값은 {{median(s.rows.map(j=>j.years))}}년이에요.</p>
<div v-if="s.provider"><button :disabled="busy" @click="analyze"><Sparkles :size="16"/>{{busy?'분석 중…':'AI로 분석하기'}}</button> {{s.provider}}에 집계 전송 · 비용 발생 가능<p>{{ai}}</p></div>
<RouterLink to="/items">해당 공고 보기 →</RouterLink>
</section></template></template>
</template>