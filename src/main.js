import { createApp } from 'vue'
import { createPinia } from 'pinia'
import { createRouter,createWebHashHistory } from 'vue-router'
import App from './App.vue'
import Board from './Board.vue'
import Items from './Items.vue'
import Posts from './Posts.vue'
import './style.css'

const routes = [
  ['/',Board],['/insights',Board],['/items',Items],['/items/:itemId',Items],
  ['/posts',Posts],['/posts/:itemId/write',Posts],['/posts/:postId',Posts]
].map(([path,component])=>({path,component}))
const router=createRouter({history:createWebHashHistory(),routes,scrollBehavior:()=>({top:0})})
// Canvas labels need fonts to be ready on their first draw.
const fonts = ['Inter','SUIT'].map(f => document.fonts.load('400 16px '+f, '온도 123'))
Promise.allSettled(fonts).then(()=>createApp(App).use(createPinia()).use(router).mount('#app'))
