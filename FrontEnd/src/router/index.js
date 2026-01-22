import Vue from "vue";
import VueRouter from "vue-router";
import Medical from "../components/MainPage.vue";

// 设置vue 路由
Vue.use(VueRouter);
const routes = [
  {
    path: "/",
    name: "Medical",
    meta: {
      title: "MedicalQA",
    },
    component: Medical,
    
  },
 
];

//History Model
const router = new VueRouter({
  mode: "history",
  base: process.env.BASE_URL,
  routes,
});
export default router;
