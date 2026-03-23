import axios from "./http";

const task = {
    // 获取任务列表接口
    getTask(params){
        return axios({
            method: "get",
            url: "/task",
            params: params
        })
    },
    // 新增用例接口 
    addTask(data){
        return axios(
            {
                method: "post",
                url: "/task",
                // 使用data属性传递请求体数据信息
                data: data
            }
        )
    },
}

export default task