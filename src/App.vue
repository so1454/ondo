<script setup>
import {useJobs} from './jobs'
import {House,ChartNoAxesCombined,BriefcaseBusiness,MessagesSquare,Bookmark,Search,ArrowUpRight} from 'lucide-vue-next'
import {useRouter} from 'vue-router'
const s=useJobs(), router=useRouter()
s.load()
const nav=[['/','홈',House],['/insights','대시보드',ChartNoAxesCombined],['/items','공고 탐색',BriefcaseBusiness],['/posts','커뮤니티',MessagesSquare]]
import {ref,watch} from 'vue'
const search=ref('')
const expanded=ref(false)
function enterMenu(event){
  if(event.pointerType==='mouse') expanded.value=true
}
function leaveMenu(event){
  if(!event.currentTarget.contains(event.relatedTarget)) expanded.value=false
}
function selectMenu(){
  expanded.value=false
  s.reset()
}
watch(()=>s.q,q=>search.value=q)
watch(()=>router.currentRoute.value.path,()=>search.value=s.q)
function find(){s.reset();s.q=search.value;router.push('/items')}
function bookmarks(){s.reset();s.savedOnly=true;router.push('/items')}
</script>
<template>
<header><div class="wrap head">
<RouterLink to="/" class="logo" @click="s.reset"><img src="/ondo.svg" width="96" height="36" alt="ondo 홈"></RouterLink>
<form class="global" @submit.prevent="find"><Search :size="16"/><input aria-label="공고 검색" placeholder="기업명 또는 직무 검색" v-model="search" maxlength="80"><button aria-label="검색 실행"><ArrowUpRight :size="16"/></button></form>
<nav aria-label="주 메뉴" :class="{expanded}"
  @pointerenter="enterMenu" @pointerleave="expanded=false"
  @focusin="expanded=$event.target.matches(':focus-visible')" @focusout="leaveMenu"
  @keydown.esc="expanded=false">
<RouterLink v-for="[url,name,icon] in nav" :key="url" :aria-label="name" :to="url" @click="selectMenu" :class="{active:url==='/'?$route.path==='/':$route.path.startsWith(url)}"><component :is="icon" :size="20"/><span>{{name}}</span></RouterLink></nav>
<button class="saved" @click="bookmarks"><Bookmark :size="17"/>관심 공고 <b>{{s.saved.length}}</b></button>
</div></header>
<main class="wrap">
<div v-if="s.status!=='ok'" class="box empty">{{s.status==='loading'?'채용 데이터를 정리하고 있어요…':'데이터를 불러올 수 없어요.'}} <button v-if="s.status==='error'" @click="s.load">다시 시도</button></div>
<RouterView v-else :key="$route.path"/>
<footer>ondo　·　SSAFY 교육용 채용 데이터 기준입니다. 현재 모집 중인 공고나 실제 시장 통계와 다를 수 있습니다.</footer>
</main>
</template>