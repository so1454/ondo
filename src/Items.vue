<script setup>
import {ref,computed,watch} from 'vue'
import {useRoute} from 'vue-router'
import {Bookmark,ArrowRight} from 'lucide-vue-next'
import Filters from './Filters.vue'
import {useJobs,num,money} from './jobs'
const route=useRoute(),s=useJobs(),job=computed(()=>s.index[route.params.itemId])
const page=ref(1),sort=ref('count')
const list=computed(()=>s.rows.slice().sort((a,b)=>b[sort.value]-a[sort.value]))
watch(list,()=>page.value=1)
function move(step){page.value+=step;window.scrollTo(0,0)}
</script>
<template>
<template v-if="!route.params.itemId">
<div class="row title"><h2>{{s.savedOnly?'관심 공고':'공고 탐색'}}</h2><Filters/></div>
<p v-if="s.q">검색어 · {{s.q}}</p><div class="row" v-if="s.chart">첨부할 차트를 준비했어요. 글을 작성할 공고를 선택하세요.<button @click="s.chart=null">첨부 취소</button></div>
<div class="row"><b>{{num(list.length)}}건</b><select v-model="sort" aria-label="정렬"><option value="count">지원자 많은 순</option><option value="salary">연봉 높은 순</option><option value="years">경력 높은 순</option></select></div>
<div class="cards"><article class="box" v-for="j in list.slice((page-1)*12,page*12)" :key="j.id">
<div class="row"><small>{{j.field}}</small><button aria-label="관심 공고 변경" :aria-pressed="s.saved.includes(j.id)" @click="s.toggle(j.id)"><Bookmark :size="18" :fill="s.saved.includes(j.id)?'#3867E8':'none'"/></button></div>
<RouterLink :to="'/items/'+j.id"><h3>{{j.title}}</h3><p>{{j.company}} · 경력 {{j.years}}년</p><div class="row"><b>연 {{money(j.salary)}}만원</b><ArrowRight :size="17"/></div></RouterLink>
</article></div>
<div class="pager" v-if="list.length"><button :disabled="page===1" @click="move(-1)">이전</button>{{page}} / {{Math.ceil(list.length/12)}}<button :disabled="page*12>=list.length" @click="move(1)">다음</button></div>
<div v-else class="empty">공고가 없어요. <button @click="s.reset">전체 보기</button></div>
</template>
<section v-else-if="job" class="box narrow">
<RouterLink to="/items">← 공고 탐색</RouterLink>
<h1>{{job.title}}</h1><p>{{job.company}} · {{job.field}} · 경력 {{job.years}}년 · 지원자 {{num(job.count)}}명</p>
<h3>산업 내 연봉 비교</h3>
<div v-for="(v,i) in [job.salary,job.median]" :key="i"><p>{{i?'동일 산업 중앙값':'선택한 공고'}} · {{money(v)}}만원</p>
<div class="meter"><div :style="{width:v/Math.max(job.salary,job.median)*100+'%',background:i?'#dfe2eb':'#3867E8'}"></div></div></div>
<div class="actions"><RouterLink class="primary" :to="'/posts/'+job.id+'/write'">{{s.chart?'차트 첨부해서 글쓰기':'이 공고로 글쓰기'}}</RouterLink>
<button @click="s.toggle(job.id)">{{s.saved.includes(job.id)?'관심 해제':'관심 등록'}}</button></div>
</section><p v-else>공고를 찾을 수 없어요.</p>
</template>