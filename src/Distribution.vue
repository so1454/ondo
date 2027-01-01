<script setup>
import {ref,onMounted,onUnmounted,watch} from 'vue'
import {init} from 'echarts/core'
import {use} from 'echarts/core'
import {BarChart} from 'echarts/charts'
import {GridComponent,TooltipComponent} from 'echarts/components'
import {CanvasRenderer} from 'echarts/renderers'
use([BarChart,GridComponent,TooltipComponent,CanvasRenderer])
const props=defineProps({data:Array}),root=ref()
let chart,observer
function draw(){
  chart.setOption({animation:false,textStyle:{fontFamily:'Inter, SUIT, sans-serif'},grid:{left:36,right:12,bottom:32,top:12},
    tooltip:{trigger:'axis',valueFormatter:n=>n+'건'},
    xAxis:{type:'category',data:props.data.map(v=>v[0]),axisTick:{show:false},axisLine:{show:false},axisLabel:{hideOverlap:true,color:'#707489',formatter:v=>parseInt(v)/1000+'천'}},
    yAxis:{type:'value',minInterval:1,splitLine:{lineStyle:{color:'#e4e7ee'}}},
    series:[{type:'bar',name:'연봉 구간별 공고',data:props.data.map(v=>v[1]),barWidth:'68%',itemStyle:{color:p=>p.dataIndex===props.data.findIndex(v=>v[1]===Math.max(...props.data.map(d=>d[1])))?'#3867E8':'#cdd1dd',borderRadius:[8,8,0,0]}}]})
}
onMounted(()=>{chart=init(root.value);draw();observer=new ResizeObserver(()=>chart.resize());observer.observe(root.value)})
watch(()=>props.data,draw)
onUnmounted(()=>{observer.disconnect();chart.dispose()})
defineExpose({png:()=>chart.getDataURL({backgroundColor:'#fff'})})
</script>
<template><div ref="root" style="height:100%" aria-label="연봉 분포"></div></template>