<script setup>
import {computed,ref} from 'vue'
import {Bar} from 'vue-chartjs'
import {Chart,BarElement,CategoryScale,LinearScale,Tooltip} from 'chart.js'
Chart.defaults.font.family='Inter, SUIT, sans-serif'
Chart.register(BarElement,CategoryScale,LinearScale,Tooltip)
const props=defineProps({data:Array})
const bar=ref()
const data=computed(()=>({labels:props.data.map(x=>x[0]),datasets:[{label:'공고 수',data:props.data.map(x=>x[1]),backgroundColor:props.data.map((_,i)=>i===0?'#3867E8':'#dfe2eb'),borderRadius:8,barThickness:16}]}))
const options={indexAxis:'y',maintainAspectRatio:false,animation:false,scales:{x:{beginAtZero:true,grid:{color:'#eef1f7'},border:{display:false},ticks:{precision:0,maxTicksLimit:5}},y:{grid:{display:false},border:{display:false},ticks:{color:'#42516c',font:{weight:400}}}}}
defineExpose({png:()=>bar.value.chart.toBase64Image()})
</script>
<template><Bar ref="bar" :data="data" :options="options" aria-label="산업별 공고 수"/></template>