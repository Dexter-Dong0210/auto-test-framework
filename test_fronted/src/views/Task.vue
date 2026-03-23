<template>
  <div>
    <v-data-table
      :headers="headers"
      :items="desserts"
      class="elevation-1"
    >
    <!-- 通过插槽关联每行的数据信息 -->
      <template v-slot:item.report="{ item }">
        <v-btn color="primary" @click="openReport(item)">
            查看报告
        </v-btn>
      </template>
    </v-data-table>
  </div>
</template>
<script>
  export default {
    data () {
      return {
        //   渲染表格体里面的内容
        desserts: [],
        headers: [
          {
            text: '任务ID',
            align: 'start',
            sortable: false,
            value: 'id',
          },
          { text: '用例信息', value: 'remark' },
          { text: '创建时间', value: 'created' },
          { text: '查看报告', value: 'report' },
        ],
      }
    },
    // 在初始化页面的时候的钩子函数
    created() {
        // 在页面初始化的时候，调用获取task列表接口，渲染任务列表数据
        this.getTask()

    },
    methods: {
        getTask(){
            // 调用task接口
            this.$api.task.getTask().then((result) => {
                if (result.data.code === 0){
                    console.log(result)
                    console.log("result.data.msg.data", result.data.msg.data)
                // 把接口的数据信息渲染到前端的表体内容中
                this.desserts = result.data.msg.data
                }
            }).catch((err) => {
                console.log(err)
            });

        },
        openReport(item){
            // 打开报告内容查看
            console.log("openReport", item)
            window.open(item.report)

        }
    }
  }
</script>