<script setup>
import {useJobs} from './jobs'
import {RotateCcw,Search} from 'lucide-vue-next'
const s=useJobs()
</script>
<template><div class="filters">

<select v-model="s.field" aria-label="산업"><option value="">전체 산업</option><option v-for="f in s.fields" :key="f">{{f}}</option></select>
<select v-model="s.years" aria-label="요구 경력"><option value="">전체 경력</option><option v-for="i in 13" :key="i" :value="i-1">{{i===1?'경력 0년':(i-1)+'년 이하'}}</option></select>
<button title="필터 초기화" aria-label="필터 초기화" @click="s.reset"><RotateCcw :size="17"/></button>
</div></template>