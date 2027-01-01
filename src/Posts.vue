<script setup>
import {ref,computed,onMounted} from 'vue'
import {useRoute,useRouter} from 'vue-router'
import axios from 'axios'
import {diffWords} from 'diff'
import {useJobs,money} from './jobs'
const route=useRoute(),router=useRouter(),s=useJobs()
const rows=ref([]),post=ref(null),title=ref(''),body=ref(''),comment=ref(''),busy=ref(false),error=ref(''),draft=ref('')
import {watch} from 'vue'
const draftKey='jobscope.draft.'+route.params.itemId
if(route.params.itemId){
  const cached=JSON.parse(sessionStorage.getItem(draftKey)||'{}')
  title.value=cached.title||'';body.value=cached.body||''
  watch([title,body],()=>sessionStorage.setItem(draftKey,JSON.stringify({title:title.value,body:body.value})))
}
const job=computed(()=>s.index[route.params.itemId||post.value?.job])
async function run(fn){
 if(busy.value)return
 busy.value=true;error.value=''
 try{await fn()}catch{error.value='요청이 완료되지 않았어요. 입력과 서버 연결을 확인해 주세요.'}
 finally{busy.value=false}
}
onMounted(()=>run(async()=>{
 if(route.params.postId)post.value=(await axios.get('/api/posts/'+route.params.postId)).data
 else if(!route.params.itemId)rows.value=(await axios.get('/api/posts')).data
}))
function publish(){run(async()=>{
 const res=await axios.post('/api/posts',{job:job.value.id,title:title.value,body:body.value,...s.chart})
 sessionStorage.removeItem(draftKey);s.chart=null;router.replace('/posts/'+res.data)
})}
function reply(){run(async()=>{
 await axios.post('/api/posts/'+post.value.id+'/comments',{body:comment.value})
 post.value.comments.push(comment.value);comment.value=''
})}
function edit(){run(async()=>draft.value=(await axios.post('/api/ai/edit',{text:body.value})).data)}
</script>
<template><section class="narrow">
<div class="row"><h2>{{route.params.itemId?'글쓰기':'커뮤니티'}}</h2><RouterLink :to="route.path==='/posts'?'/items':'/posts'">{{route.path==='/posts'?'공고 선택 후 글쓰기 →':'전체 글'}}</RouterLink></div>
<p v-if="error" role="alert">{{error}}</p>
<RouterLink v-if="job" class="box link" :to="'/items/'+job.id">{{job.company}} · {{job.title}} · {{money(job.salary)}}만원</RouterLink>
<form v-if="route.params.itemId&&job" class="box" @submit.prevent="publish">
<input aria-label="제목" v-model.trim="title" maxlength="100" placeholder="제목" required>
<textarea aria-label="내용" v-model="body" maxlength="4000" placeholder="이 공고에 관한 생각을 남겨보세요." @input="draft=''" required></textarea>
<div v-if="s.chart"><p>{{s.chart.caption}}</p><img :src="s.chart.chart" alt="첨부 차트"><button type="button" @click="s.chart=null">첨부 취소</button></div>
<RouterLink v-else to="/insights">대시보드에서 차트 선택하기 ↗</RouterLink>
<div v-if="s.provider"><button type="button" :disabled="busy||!body.trim()" @click="edit">AI 교정</button> 본문을 {{s.provider}}에 전송 · 비용 발생 가능</div>
<div v-if="draft"><p><span v-for="(d,i) in diffWords(body,draft)" :key="i" :class="{added:d.added,removed:d.removed}">{{d.value}}</span></p><button type="button" @click="body=draft;draft=''">교정 적용</button></div>
<button class="primary" :disabled="busy||!body.trim()||!title">등록하기</button></form>
<article v-else-if="post" class="box"><h2>{{post.title}}</h2><p class="body">{{post.body}}</p>
<template v-if="post.chart"><p>{{post.caption}}</p><img :src="post.chart" alt="첨부 차트"></template>
<h3>댓글 {{post.comments.length}}</h3><p v-for="(c,i) in post.comments" :key="i">{{c}}</p>
<form class="row" @submit.prevent="reply"><input aria-label="댓글" placeholder="댓글을 남겨보세요" v-model.trim="comment" required maxlength="500"><button :disabled="busy||!comment">등록</button></form></article>
<template v-else-if="route.path==='/posts'"><RouterLink v-for="p in rows" :key="p.id" class="box link" :to="'/posts/'+p.id"><small>{{s.index[p.job]?.company}}</small><h3>{{p.title}}</h3></RouterLink>
<div class="box empty" v-if="!rows.length&&!busy&&!error">첫 번째 공고 분석을 공유해 보세요.<p><RouterLink to="/items">공고 둘러보기 →</RouterLink></p></div></template>
</section></template>