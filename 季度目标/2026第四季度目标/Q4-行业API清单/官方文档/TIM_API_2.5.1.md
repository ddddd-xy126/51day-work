# TIM API 2.5.1

> 来源：https://wdpapidoc.51aes.com/apifunc/wdpapi （typeId=6, versionId=130），抓取于 2026-10-27

## SDK安装

### SDK安装（id: 1564）

#### 安装SDK

1.安装方式

```javascript
npm install wdpapi
npm install 51timapi
```

2. 工程中引入TimApi

```javascript
import WdpApi from "wdpapi";
import TimApi from '51timapi';
```

3. 初始化插件

```javascript
// 设置初始化参数
const config = {
    "id": "player", //渲染容器dom id
    "url": "https://dtp-api.51aes.com/Renderers/Any/order", //渲染服务地址
    "order": "8099702a64dbb8ef4a0a2f7b5b1c42b0", //渲染口令
    "resolution": [1920,1080], //场景输出分辨率;
    "debugMode": "normal", //[可选] none:不打印日志, normal:普通日志
    "keyboard": { //[可选]
        "normal": false, //[可选]  键盘事件(wasd方向)开启关闭
        "func": false //[可选]  浏览器F1~F12功能键开启关闭
    }
}

// 实例化wdpapi对象
const App = new WdpApi(config);

// 绑定TimApi功能到wdpapi对象
const res = await App.Plugin.Install(TimApi);
console.log(res.result.id)

// 插件卸载
await App.Plugin.Uninstall(res.result.id);
```

## 交通流

### 实时交通流（id: 1546）

#### 创建交通流

通过websocket接入数据实时交通流数据，同时接入的所有交通流包含的交通实体数据量不宜大于2000个。如果超过2000个请向商务咨询购买“TDP数据处理服务”。

```javascript
const TrafficFlow = new App.TrafficFlow({
    trafficDataUrl: "ws://10.66.9.186:5681/965"    // 推荐使用ws，不建议使用wss
})
const res = await App.Scene.Add(TrafficFlow)
```

[{"id":622,"name":"创建交通流","url":"/profile/upload/2026/02/08/创建交通流\_20260208202130A018.gif","type":3,"raw":{"id":622,"fileName":"创建交通流.gif","path":"/profile/upload/2026/02/08/创建交通流\_20260208202130A018.gif","type":3,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-02-08T20:21:31","createdBy":"admin","updatedAt":"2026-02-08T20:21:31","updatedBy":"admin"}}]

#### 交通流数据结构

交通流是指孪生场景当中以数据驱动的车辆、行人或其他移动孪生体的运动路径汇聚、交织构成的轨迹网络。构成交通流的孪生个体元素（如车、人等）我们称之为交通实体或交通体。交通流的数据结构包括车辆的位置（经纬度、相对坐标）、行驶方向、高程等信息。数据以离线或在线方式通过API的方式推送给场景，对场景内的交通流进行实时数据驱动。

**【精简版】：TIM API的交通流内置强大的可视化算法，仅需要少量核心数据即可呈现良好的可视化效果。** **[vmodel对应的交通体模型资产id对照表](https://doc.weixin.qq.com/sheet/e3_ADcAAwYIAFAmnC8VzCwSK6AF3qXFH?scode=ACQA0Qe1ABECzsmdqAADcAAwYIAFA&tab=6n8ji3)**

```javascript
//交通流数据精简版：仅包含核心必填内容
{
    "version": "2.0.0", //必填，字符串类型。参数字段版本号：默认由51WORLD制定，如需修改需用户与51WORLD共同商定。
    "data_list": [
        {
            "vid": "沪A78F30", // 必填，字符串类型。交通实体id：有车牌号就放车牌号，无车牌号可以写自定义的
            "vmodel": "1000019", // 必填，字符串类型。交通实体模型id：用于确定模型资产，点击下方链接查看资产ID对应的列表
            "vtype": "Ambulance", // 必填，字符串类型。交通实体气泡类型，默认的枚举值包括Ambulance，项目中可对气泡类型和枚举值单独定义
            "coord_type": "Geo", // 必填，字符串类型。交通实体坐标类型：默认为世界坐标（WCS）：Geo。可选用户坐标（UCS）：Local
            "coord": "114.587445475,30.584544244", // 必填，字符串类型。根据坐标类型Geo：默认传经纬度，Local，也可传以米为单位的坐标值，例如"100,200"；
            //坐标可以传高度，不带高度的话使用默认碰撞检测的高度。带高度坐标数据如："114.587445475,30.584544244,20" 或"100,200,20"
        }
    ]
}
```

**【完整版】：TIM API的交通流可以支持各类扩展信息，用户可根据实际项目需求添加选填内容扩展信息**

```javascript
//交通流数据完整版：包含所有可选内容，支持各种扩展
{
    "version": "2.0.0", //必填，字符串类型。参数字段版本号：默认由51WORLD制定，如需修改需用户与51WORLD共同商定。
    "data_id": "1", // 字符串类型。交通流数据id：可选字段，用于后续检索数据，可不填
    "data_type": "Simulation", // 字符串类型。交通流类型：可选字段，用于后续筛选数据种类，可不填
    "data_list": [
        {
            "vid": "沪A78F30", // 必填，字符串类型。交通实体id：有车牌号就放车牌号，无车牌号可以写自定义的
            "vmodel": "1000019", // 必填，字符串类型。交通实体模型id：用于确定模型资产，点击下方链接查看资产ID对应的列表
            "vtype": "Ambulance", // 必填，字符串类型。交通实体模型：用于识别车辆类型生成指定样式气泡或者进行分类管理，分类标准另外提供
            "coord_type": "Geo", // 必填，字符串类型。交通实体坐标类型：默认为世界坐标（WCS）：Geo。可选用户坐标（UCS）：Local
            "coord": "114.587445475,30.584544244", // 必填，字符串类型。根据坐标类型Geo：默认传经纬度，Local，也可传以米为单位的坐标值，例如"100,200"；
            //坐标可以传高度，不带高度的话使用默认碰撞检测的高度;
            //带高度坐标如："114.587445475,30.584544244,20" 或"100,200,20"
            "direction": 12.5, // 选填，数值类型。交通实体朝向：可选字段, 单位为角度，正东方向为0，顺时针方向为正（0~360），无该字段时会自动计算
            "speed": 50.8, // 选填，数值类型。交通实体速度：可选字段, 单位：km/h, 无该字段时会自动计算
            "timestamp": 1640671912050, //选填，数值类型。时间戳：可选字段, Unix 时间戳(ms), 用于历史数据仿真，实时车流无需填写
            "vinfo": { 
                // vinfo中的内容为交通实体附加信息，除了交通体气泡相关内容外，下列的plate_type、color、veh_color、status、over_speed、plate_color等字段关联的功能，均为项目定制化功能，根据项目需要进行定制。相关字段仅为常用定制项的示例
                "target_trace_channel": 0  //碰撞通道编号，针对复杂立交等道路上下重叠的情况，可根据车辆所在匝道传入不同的碰撞通道编号，使车辆行驶在准确的匝道上。此功能需要在项目中对模型进行拆分处理，此参数缺省时，使用默认通道
                "plate_type": "", // 字符串类型。车牌类型：车牌按国标类型，对应的颜色都是标准的，可以用颜色描述也可以用车辆类型描述
                "color": "#FF0000", // 字符串类型。车身颜色：HEX颜色值
                "veh_color": "白色", // 字符串类型。车身颜色
                "status": "Normal", // 字符串类型。车辆状态：可以自定义，如：正常，超速，碰撞等
                "over_speed": "超速10%", // 字符串类型。超速百分比
                "plate_color": "#0000FF", // 字符串类型。车牌颜色
                //交通体气泡相关内容：
                "bubble_url": "https://test.com/test.html", // 字符串类型。表示交通体不使用默认气泡样式，改为显示url中的web页面，不传该字段则使用默认气泡样式
                "bubble_size": "500,350", // 字符串类型。web页面气泡大小，像素值
                "bubble_origin": "0", // 字符串类型。web页面气泡原点位置，可选0或1。0: 气泡底部中心作为原点，原点在车辆上方； 1: 气泡左上角作为原点，原点在车辆底部;
                "bubble_offset": "0,0", // 字符串类型。web页面气泡距原点偏移，X正方向向右，Y正方向向下
                "bubble_scale_policy": "auto", // 字符串类型。web页面气泡大小缩放规则。可选 auto:自动进行scale,近大远小；fixed:固定scale
                "bubble_min_scale": "0.12", // 字符串类型。auto策略下，web页面气泡尺寸最小的缩放值
                "bubble_max_scale": "0.8", // 字符串类型。auto策略下，web页面气泡尺寸最大的缩放值
                "bubble_fixed_scale": "0.8", // 字符串类型。fixed策略下固定大小缩放比例，不传默认为1.0
            }
        }
    ]
}
```

#### 成员

```javascript
//更新交通流地址
TrafficFlow.Update({
    trafficDataUrl: "ws://10.66.9.186:5681/965" // 符合规范的websocket链接
})

//删除交通流
TrafficFlow.Delete()

//获取交通流信息
TrafficFlow.GetTrafficFlowInfo()

//根据交通体id获取交通流中的交通体信息
TrafficFlow.GetTrafficVehicleInfo("v-10") // v-10为交通体ID

//获取交通流内的全量交通体信息
TrafficFlow.GetAllTrafficVehicleInfo() // v-10为交通体ID

//交通流启停和交通体气泡显隐控制
TrafficFlow.RunTrafficFlowAction(
 "Pause" 
//交通流暂停：Pause；播放：Play；显示：Show；隐藏：Hide；
//气泡隐藏：HideBubbles；气泡显示：ShowBubbles；
//开启点击查询：EnableQuery；关闭点击查询：DisableQuery
)

//开启/关闭速度包围盒
TrafficFlow.ToggleSpeedBox(true) // 打开ture，关闭 false

//通过ID唤起交通体气泡
TrafficFlow.FocusTrafficVehicles(["id1","id2"]) //仅显示当前气泡交通体id的气泡。传空数组表示显示所有气泡

//获取当前聚焦的交通体ID
TrafficFlow.GetFocusedTrafficVehicles()
```

## 镜头

### 镜头跟车（id: 1550）

#### 点击跟车

调用后将进入一个特殊状态，在该状态下，点击交通体时会镜头会进入跟随状态。视角可选驾驶员视角（默认为左舵）、第一人称视角或第三人称视角。

```javascript
App.TrafficCamAPI.FollowVehicleByClick({
    clickToFollow: false,
    followMode: "None", //None不跟随，Driver驾驶视角（第一人称视角），Follower第三人称跟随视角
    enableFollowControl: true // 可选参数，为true时允许在TopView和Follower模式下鼠标控制视角

})
```

[{"id":633,"name":"镜头跟车","url":"/profile/upload/2026/02/08/镜头跟车\_20260208202133A029.gif","type":3,"raw":{"id":633,"fileName":"镜头跟车.gif","path":"/profile/upload/2026/02/08/镜头跟车\_20260208202133A029.gif","type":3,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-02-08T20:21:33","createdBy":"admin","updatedAt":"2026-02-08T20:21:33","updatedBy":"admin"}}]

#### 通过交通体ID触发场景镜头追踪

通过交通体的唯一id触发对指定交通体的追踪。

```javascript
App.TrafficCamAPI.FollowVehicleByID({
    vehicleId: "", // 车牌号
    followMode: "Follower", //None不跟随，Driver驾驶视角，Follower第三人称跟随视角
    enableFollowControl: true // 可选参数，为true时允许在TopView和Follower模式下鼠标控制视角
})
```

#### 取消追踪交通体模式

退出场景镜头追踪交通体模式

App.TrafficCamAPI.CancelFollowVehicle()

### 镜头沿道路漫游（id: 1551）

#### 场景镜头沿道路漫游

该功能可使场景镜头沿着道路进行漫游，并且可使用里程桩号指定需漫游的路段

#### 加载公路里程桩号坐标信息

```javascript
App.TrafficCamAPI.LoadTrafficCameraTourData({
    "url": "D:/ZS_1.js", //桩号文件路径
    "list_id": "1" // 数据ID
})
```

公路里程桩号坐标文件内容示例：

[

{

"Name": "WSK2+589", //里程桩号

"Heading": 5.8434575191740592, //道路方向

"Lat": 22.522518471481607, //桩号坐标的纬度

"Lng": 113.97579440904353 //桩号坐标的经度

},

{

"Name": "WSK2+590",

"Heading": 6.1333222229242219,

"Lat": 22.522517551721165,

"Lng": 113.97580407859216

},

{

"Name": "WSK2+591",

"Heading": 6.7837368250128,

"Lat": 22.522516586528834,

"Lng": 113.97581374295355

},

{

"Name": "WSK2+592",

"Heading": 7.338033745080172,

"Lat": 22.522515519473821,

"Lng": 113.97582339492367

}

]

#### 场景镜头沿道路漫游

```javascript
App.TrafficCamAPI.StartTrafficCameraTour({
    "list_id": "1",
    "start_station_name": "ZSK1+181",  //漫游起点桩号 ，可置空，置空时将从距离镜头最近的桩号开始漫游
    "target_station_name": "ZSK2+533",  //漫游终点桩号
    "speed": "50",   //漫游速度
    "time": 1,          //总体运动时间（speed缺省时有效）
    "height": 5,       //镜头高度
    "target_offset": [1, 10, 20],//相对终点桩号的偏移量，单位m，车道方向为x轴正方向，上方为z轴正方向，右手坐标系
    "rotation": {              //镜头角度
        "pitch": -10,     //俯仰角（0，-90）
        "yaw": 0           //偏航角（车道方向为0度，左负右正）
    }
})
```

#### 设置场景镜头沿道路漫游状态

```javascript
App.TrafficCamAPI.UpdateTrafficCameraTour({
    "Mode": "Pause"   //Pause暂停；play开始；stop停止
})
```

回调事件：

//相机变化回调事件

App.TrafficCamAPI.OnTrafficCamStatusChanged((info) => {

console.log(info)

});

## 覆盖物

### 车道热力图（id: 1552）

#### 创建车道热力图

创建车道级的高精度热力图，热力数据根据车流情况实时计算，热力图可实现秒级更新（此功能依赖定制的交通流后端服务模块）

```javascript
const TrafficRoadNetworkHeatMap = new App.TrafficRoadNetworkHeatMap({
    "RoadMeshDataUrl":"E://Projects//URP0823//NanNing_ortho1.xodr", // 路网文件路径
    "HeatMapPointsDataUrl": "ws://10.66.8.162:33021/AnalyzeResult", // 热力图数据地址
    "ComparedHeatMapPointsDataUrl": "ws://10.66.8.162:33022/ComparedResult",  //对比的热力图数据地址
    "height": 0.25, // 热力图高度
    "compare": true // 是否开启对比同屏对比
     "colorSymbols": [
         {"minSpeed": 0,"maxSpeed": 60,"color": "#FF0000"},
         {"minSpeed": 60,"maxSpeed": 90,"color": "#FFFF00"},
         {"minSpeed": 90,"maxSpeed": 100,"color": "#0000FF"},
         {"minSpeed": 100,"maxSpeed": 320,"color": "#00FF00"}
    ]
})
const res = await App.Scene.Add(TrafficRoadNetworkHeatMap)
```

[{"id":614,"name":"车道热力图","url":"/profile/upload/2026/02/08/车道热力图\_20260208202126A010.png","type":2,"raw":{"id":614,"fileName":"车道热力图.png","path":"/profile/upload/2026/02/08/车道热力图\_20260208202126A010.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-02-08T20:21:27","createdBy":"admin","updatedAt":"2026-02-08T20:21:27","updatedBy":"admin"}}]

#### 成员函数

```javascript
//删除车道热力图
async function ClearByEids() {
  TrafficRoadNetworkHeatMap.Delete()
}
```

### 交通流统计截面（id: 1553）

#### 创建交通流统计截面

```javascript
const TrafficSectionFlow = new App.TrafficSectionFlow({
    startLonLat: [113.11111,23.01],//截面起点
    endLonLat: [113.11111,23.02], //截面终点
    opacity: 0.5, //透明度，取值范围0到1
    hexColor: "ff00ff",//颜色，HEX值
    height: 20//高度
})
const res = await App.Scene.Add(TrafficSectionFlow)
```

[{"id":620,"name":"交通流统计截面","url":"/profile/upload/2026/02/08/交通流统计截面\_20260208202130A016.gif","type":3,"raw":{"id":620,"fileName":"交通流统计截面.gif","path":"/profile/upload/2026/02/08/交通流统计截面\_20260208202130A016.gif","type":3,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-02-08T20:21:30","createdBy":"admin","updatedAt":"2026-02-08T20:21:30","updatedBy":"admin"}}]

#### 成员函数

```javascript
//获取截面流量统计结果
TrafficSectionFlow.GetSectionFlowStatistics()

//删除截面
TrafficSectionFlow.Delete()
```

### 交通流统计围栏（id: 1554）

#### 创建交通流统计围栏

创建一个或多个隐形的面域，统计面域内部的交通体id，统计结果会实时返回

```javascript
async function RunCustomizeApi() {
  const jsondata = {
				"apiClassName": "TrafficFlowAPI",
				"apiFuncName": "SetBoundaryInfo",
				"args":
				{
					"guid": "",
					"boundaries": [
						{
							"boundaryId": "TestId", //围界id（自定义）
							"positions": [ //围界顶点
								[ 121, 31, 0 ],
								[ 121, 31, 0 ],
								[ 121, 31, 0 ]
							]
						},
                    {
							"boundaryId": "TestId2",
							"positions": [
								[ 121, 31, 0 ],
								[ 121, 31, 0 ],
								[ 121, 31, 0 ]
							]
						}
					]
				}
}


  const res = await App.Customize.RunCustomizeApi(jsondata);
  console.log(res);

}

RunCustomizeApi();
```

#### 统计结果监听

```javascript
{
    "type": 1,
    "event_name": "OnProcessAlertBoundary",
    "args": {
        "data": [
            {
                "boundaryId": "", //围栏ID
                "vehicleId": [] //交通体ID
            },
            {
                "boundaryId": "",
                "vehicleId": []
            }
        ]
    }
}
```

### 车辆引导线（id: 1555）

#### 创建车辆引导线

车辆引导线应用于为网联车辆、AGV车辆等类型的车辆绘制系统下发的预定路线

#### 创建车辆引导线

```javascript
App.TimGuideLine.CreateTIMGuideLine({
    "GuideLines": [{
        "vehicleId": "l1", // 车辆vid  创建车流时 ws 中传入的massage中的vid
        "Color_Pre": "#0F55F5", // 车前颜色
        "Color_Post": "#AA0005", // 车后颜色
        "polyline": [
            [
                117.30203333306301,
                38.90798229882037
            ],
            [
                117.30203530436518,
                38.907978015471384
            ],
            [
                117.30204699434899,
                38.90793433699545
            ],
            [
                117.30204874682879,
                38.90792761121343
            ],
            [
                117.3020503996861,
                38.90792086572872
            ]
        ]
    }, {
        "vehicleId": "l2",
        "Color_Pre": "#0F55F5",
        "Color_Post": "#AA0005",
        "polyline": [
            [
                117.30170785784569,
                38.90729196404028
            ],
            [
                117.30168191511423,
                38.9072786607969
            ],
            [
                117.30167335661509,
                38.907269545748234
            ],
            [
                117.30166669078757,
                38.90725953495349
            ],
            [
                117.30166207704999,
                38.90724883795114
            ],
            [
                117.30165962501801,
                38.90723772443371
            ]
        ]
    }]
})
```

#### 成员函数

```javascript
//删除引导线
App.TimGuideLine.DeleteTIMGuideLine(
    {
        "list": ["l1", "l2"]
    }
)
```

### v2x飞线（id: 1556）

#### 创建v2x飞线

V2X飞线用于动态创建路侧设备与车辆、车辆于车辆之间的飞线，描述它们间的通信关系

```javascript
const jsondata ={
        "apiClassName": "TIMV2XLineAPI",
        "apiFuncName": "ConnectTIMV2XLine",
        "args": {
                "guid": "",
                "DataUrl": "ws://10.66.8.47:8765"
        }
}
const res = await App.Customize.RunCustomizeApi(jsondata);
console.log(res);
```

[{"id":615,"name":"飞线","url":"/profile/upload/2026/02/08/飞线\_20260208202126A011.png","type":2,"raw":{"id":615,"fileName":"飞线.png","path":"/profile/upload/2026/02/08/飞线\_20260208202126A011.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-02-08T20:21:27","createdBy":"admin","updatedAt":"2026-02-08T20:21:27","updatedBy":"admin"}}]

#### 数据样例

```javascript
{
    "V2XLines": [
        {
            "FromID": "1200002174",  //起点设备/车辆ID
            "TolD": "1200002180",//终点设备/车辆ID
            "width": 1,  //宽度
            "type": "dashed",//样式类型
            "color": "0cB4FFFF",//颜色 hexA
            "text": "text_4",  //文字
            "text_color": "FFFFFFFF", //文字颜色 
            "text size": 25  //字体大小
        },
        {
            "FromlD": "1200002180",
            "ToID": "1200002483",
            "width": 1,
            "type": "dashed",
            "color": "0cB4FFFF",
            "text": "text_24",
            "text_color": "FFFFFFFF",
            "text_size": "25"
        }
    ]
}
```

#### 成员函数

```javascript
//断开ws，删除所有飞线
const jsondata ={
        "apiClassName": "TIMV2XLineAPI",
        "apiFuncName": "ConnectTIMV2XLine",
        "args": {
                "guid": "",
                "DataUrl": "ws://10.66.8.47:8765"
        }
}
const res = await App.Customize.RunCustomizeApi(jsondata);
console.log(res);
```

### 激光雷达（id: 1557）

#### 激光雷达

激光雷达特效，可还原激光雷达的工作原理特征以及被遮挡效果

```javascript
const jsondata ={
	"apiClassName": "TIMV2XLineAPI",
	"apiFuncName": "CreateTIMV2XPoint",
	"args": {
		"guid": "",
		"V2XPoint": {
			"ID": "1200000612",//v2x 设备ID，场景中预置
			"Type": "Radar",//设备类型 雷达：Radar 
			"is360": false,//是否使用360环绕
			"Color": "0ffff0FF",//特效颜色
			"ScanColor": "fff000FF",//扫描特效颜色
			"Speed": 0.3,//扫描速度
			"opacity": 0.4,//特效透明度
			"XFOV": 90,//特效横向范围
			"YFOV": 30,//特效纵向范围
			"ScanRange": 30,//扫描范围
			"YawValue": 90,//朝向，0为默认向东
			"PitchValue": -10,//俯仰角
			"Radius": 1000//辐射范围
		}
	}
}
const res = await App.Customize.RunCustomizeApi(jsondata);
console.log(res);
```

[{"id":609,"name":"激光雷达","url":"/profile/upload/2026/02/08/激光雷达\_20260208202120A005.jpg","type":2,"raw":{"id":609,"fileName":"激光雷达.jpg","path":"/profile/upload/2026/02/08/激光雷达\_20260208202120A005.jpg","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-02-08T20:21:21","createdBy":"admin","updatedAt":"2026-02-08T20:21:21","updatedBy":"admin"}}]

#### 成员函数

```javascript
//删除特效
const jsondata ={
	"apiClassName": "TIMV2XLineAPI",
	"apiFuncName": "DeleteTIMV2XPoint",
	"args": {
		"list":  [{
			"ID": "1200000612",//待删除特效的V2X设备ID
			"Type": "Radar"//待删除特效的V2X设备类型
		}, {
			"ID": "1200000532",
			"Type": "Camera"
		}, {
			"ID": "1200000604",
			"Type": "Miwave"
		}]
	}
}
const res = await App.Customize.RunCustomizeApi(jsondata);
console.log(res);
```

### 毫米波雷达（id: 1558）

#### 毫米波雷达

毫米波雷达特效，可还原毫米波雷的波动工作效果和不易被细小物体遮挡的原理特征

```javascript
const jsondata ={
	"apiClassName": "TIMV2XLineAPI",
	"apiFuncName": "CreateTIMV2XPoint",
	"args": {
		"guid": "",
		"V2XPoint": {
			"ID": "1200000529",//v2x 设备ID，场景中预置
			"Type": "Miwave",
			"color": "0ffff0FF",
			"opacity": 0.4,
			"XFOV": 90,//横向范围
			"YFOV": 30,//纵向范围
			"YawValue": 90,//朝向，0为默认向东
			"PitchValue": 0,//俯仰角
			"Radius": 1000//辐射范围
		}
	}
}
const res = await App.Customize.RunCustomizeApi(jsondata);
console.log(res);
```

[{"id":611,"name":"毫米波雷达","url":"/profile/upload/2026/02/08/毫米波雷达\_20260208202123A007.png","type":2,"raw":{"id":611,"fileName":"毫米波雷达.png","path":"/profile/upload/2026/02/08/毫米波雷达\_20260208202123A007.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-02-08T20:21:23","createdBy":"admin","updatedAt":"2026-02-08T20:21:23","updatedBy":"admin"}}]

#### 成员函数

```javascript
//删除特效
const jsondata ={
	"apiClassName": "TIMV2XLineAPI",
	"apiFuncName": "DeleteTIMV2XPoint",
	"args": {
		"list":  [{
			"ID": "1200000612",//待删除特效的V2X设备ID
			"Type": "Radar"//待删除特效的V2X设备类型
		}, {
			"ID": "1200000532",
			"Type": "Camera"
		}, {
			"ID": "1200000604",
			"Type": "Miwave"
		}]
	}
}
const res = await App.Customize.RunCustomizeApi(jsondata);
console.log(res);
```

### 摄像头（id: 1559）

#### 摄像头感知范围特效

```javascript
const jsondata ={
	"apiClassName": "TIMV2XLineAPI",
	"apiFuncName": "CreateTIMV2XPoint",
	"args": {
		"guid": "",
		"V2XPoint": {
			"ID": "1200000532",//v2x 设备ID，场景中预置
			"Type": "Camera",//设备类型 相机：Camera
			"Color": "0ffff0FF",//特效颜色
			"opacity": 0.4,//特效透明度
			"XFOV": 90,//特效横向范围
			"YFOV": 50,//特效纵向范围
			"YawValue": 90,//朝向，0为默认向东
			"PitchValue": -10,//俯仰角
			"Radius": 1000//辐射范围
		}
	}
}
const res = await App.Customize.RunCustomizeApi(jsondata);
console.log(res);
```

[{"id":616,"name":"摄像头","url":"/profile/upload/2026/02/08/摄像头\_20260208202126A012.png","type":2,"raw":{"id":616,"fileName":"摄像头.png","path":"/profile/upload/2026/02/08/摄像头\_20260208202126A012.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-02-08T20:21:27","createdBy":"admin","updatedAt":"2026-02-08T20:21:27","updatedBy":"admin"}}]

#### 成员函数

//删除特效

const jsondata ={

"apiClassName": "TIMV2XLineAPI",

"apiFuncName": "DeleteTIMV2XPoint",

"args": {

"list": [{

"ID": "1200000612",//待删除特效的V2X设备ID

"Type": "Radar"//待删除特效的V2X设备类型

}, {

"ID": "1200000532",

"Type": "Camera"

}, {

"ID": "1200000604",

"Type": "Miwave"

}]

}

}

const res = await App.Customize.RunCustomizeApi(jsondata);

console.log(res);

### 交通事件（id: 1560）

#### 添加交通事件

```javascript
const jsondata =  {                                                                                                       
      "apiClassName": "WdpSceneAPI",
      "apiFuncName": "CreateEntities",                                                                                        
      "args": {                                                                                                       
          "guid": "",
          "createEntityParams": [
              {
                  "EntityType": "BP_TIMEventEntity_C",  //固定参数
                  "VisibleAtom": {
                      "bVisible": true   //固定参数
                  },
                  "TransformAtom": {
                      "location": [119.95300506313519, 31.780575326087488, 0], //坐标
                      "rotator": {//姿态旋转
                          "pitch": 0,
                          "yaw": 0,
                          "roll": 0
                      },
                      "scale3d": [1, 1, 1] //缩放
                  },
                  "TIMEventIndexAtom": {
                      "EventIndex": 0   //事件类型0单车事故 1两车事故 2多车事故 3车辆起火 4抛洒物 5设备故障 6道路施工占道 7危险品泄露 8道路结冰 9锥桶 10障碍物当道
                  }
              }
          ],
                "operations": {
                        "calculateCoordZ": {
                                "coordZRef": "surface",  //surface:表面;ground:地面;altitude:海拔
                                "coordZOffset": 0.1  //高度
                        }
                }
      }
  }
const res = await App.Customize.RunCustomizeApi(jsondata);
console.log(res); //从回调中获取事件EID
```

[{"id":682,"url":"/profile/upload/2026/09/03/企业微信截图\_17883982227672\_20260903144943A078.png","name":"道路结冰","type":2,"raw":{"id":682,"fileName":"企业微信截图\_17883982227672.png","path":"/profile/upload/2026/09/03/企业微信截图\_17883982227672\_20260903144943A078.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-09-03T14:49:44","createdBy":"admin","updatedAt":"2026-09-03T14:49:44","updatedBy":"admin"}},{"id":683,"url":"/profile/upload/2026/09/03/企业微信截图\_17883982517727\_20260903144943A079.png","name":"障碍物当道","type":2,"raw":{"id":683,"fileName":"企业微信截图\_17883982517727.png","path":"/profile/upload/2026/09/03/企业微信截图\_17883982517727\_20260903144943A079.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-09-03T14:49:44","createdBy":"admin","updatedAt":"2026-09-03T14:49:44","updatedBy":"admin"}},{"id":684,"url":"/profile/upload/2026/09/03/企业微信截图\_1788398124668\_20260903144943A080.png","name":"车辆起火","type":2,"raw":{"id":684,"fileName":"企业微信截图\_1788398124668.png","path":"/profile/upload/2026/09/03/企业微信截图\_1788398124668\_20260903144943A080.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-09-03T14:49:44","createdBy":"admin","updatedAt":"2026-09-03T14:49:44","updatedBy":"admin"}},{"id":685,"url":"/profile/upload/2026/09/03/企业微信截图\_1788398237952\_20260903144943A081.png","name":"锥桶","type":2,"raw":{"id":685,"fileName":"企业微信截图\_1788398237952.png","path":"/profile/upload/2026/09/03/企业微信截图\_1788398237952\_20260903144943A081.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-09-03T14:49:44","createdBy":"admin","updatedAt":"2026-09-03T14:49:44","updatedBy":"admin"}},{"id":686,"url":"/profile/upload/2026/09/03/企业微信截图\_17883978577339\_20260903144943A083.png","name":"单车事故","type":2,"raw":{"id":686,"fileName":"企业微信截图\_17883978577339.png","path":"/profile/upload/2026/09/03/企业微信截图\_17883978577339\_20260903144943A083.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-09-03T14:49:44","createdBy":"admin","updatedAt":"2026-09-03T14:49:44","updatedBy":"admin"}},{"id":687,"url":"/profile/upload/2026/09/03/企业微信截图\_17883982055347\_20260903144943A082.png","name":"危险品泄露","type":2,"raw":{"id":687,"fileName":"企业微信截图\_17883982055347.png","path":"/profile/upload/2026/09/03/企业微信截图\_17883982055347\_20260903144943A082.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-09-03T14:49:44","createdBy":"admin","updatedAt":"2026-09-03T14:49:44","updatedBy":"admin"}},{"id":679,"url":"/profile/upload/2026/09/03/企业微信截图\_17883978915787\_20260903144942A075.png","name":"两车事故","type":2,"raw":{"id":679,"fileName":"企业微信截图\_17883978915787.png","path":"/profile/upload/2026/09/03/企业微信截图\_17883978915787\_20260903144942A075.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-09-03T14:49:43","createdBy":"admin","updatedAt":"2026-09-03T14:49:43","updatedBy":"admin"}},{"id":680,"url":"/profile/upload/2026/09/03/企业微信截图\_17883981843909\_20260903144943A076.png","name":"道路施工占道","type":2,"raw":{"id":680,"fileName":"企业微信截图\_17883981843909.png","path":"/profile/upload/2026/09/03/企业微信截图\_17883981843909\_20260903144943A076.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-09-03T14:49:43","createdBy":"admin","updatedAt":"2026-09-03T14:49:43","updatedBy":"admin"}},{"id":681,"url":"/profile/upload/2026/09/03/企业微信截图\_17883981459999\_20260903144943A077.png","name":"抛洒物","type":2,"raw":{"id":681,"fileName":"企业微信截图\_17883981459999.png","path":"/profile/upload/2026/09/03/企业微信截图\_17883981459999\_20260903144943A077.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-09-03T14:49:43","createdBy":"admin","updatedAt":"2026-09-03T14:49:43","updatedBy":"admin"}},{"id":678,"url":"/profile/upload/2026/09/03/企业微信截图\_17883981667939\_20260903144942A074.png","name":"设备故障","type":2,"raw":{"id":678,"fileName":"企业微信截图\_17883981667939.png","path":"/profile/upload/2026/09/03/企业微信截图\_17883981667939\_20260903144942A074.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-09-03T14:49:42","createdBy":"admin","updatedAt":"2026-09-03T14:49:42","updatedBy":"admin"}}]

#### 更新交通事件类型

```javascript
const jsondata =    {
    "apiClassName": "WdpSceneAPI",
    "apiFuncName": "UpdateEntities",
    "args": {
        "guid": "",
        "eidToNewEntityParams": {
            "-9151314247925975930": {  //eid
                  "VisibleAtom": {
                      "bVisible": false  //显示/隐藏
                  },
                  "TIMEventIndexAtom": {
                      "EventIndex": 6  //事件类型
                  }
                
            }
        }
    }
}
const res = await App.Customize.RunCustomizeApi(jsondata);
console.log(res);
```

#### 删除交通事件

```javascript
const jsondata =  {
                      "apiClassName": "WdpSceneAPI",
                      "apiFuncName": "RemoveEntityByEids",
                      "args":{
                            "guid": "",
                             "eids": ["-9151314247928716208"]
                           }
                        }
const res = await App.Customize.RunCustomizeApi(jsondata);
console.log(res);
```

## 信控

### 信号灯控制（id: 1561）

#### 信控功能

信控相关接口用于展示路口信号灯的灯态（颜色、倒计时）以及车道的通行状态

#### 创建停止线

```javascript
App.TimSignal.CreateTIMSignal({
    "SignalLines": [
        {
            "LaneID": "12",//车道ID，可置空
            "NodeID": "1",//路口ID，可置空
            "RoadID_c": "1",//道路ID，可置空
            //停止线端点坐标
            "coord1": [117.31884370955275,38.989795506281467],
            "coord2": [117.31890374051923,38.989940666684802],
            "customId": "1001",//停止线ID
            "Inclination":"0",  //倾斜角度（用以控制箭头图标的平行四边形倾斜度）
            "customProperties": {  //停止线自定义属性，供定制化功能拓展使用，可置空
                "NodeID_c": "A路口",  //可置空
                "PhaseID": "相位1",//可置空
                "LightID": "信号灯1296"//可置空
            }
        },
        {
            "LaneID": "12",
            "NodeID": "1",
            "RoadID_c": "1",
            //停止线端点坐标
            "coord1": [117.31884370955275,38.989795506281467],
            "coord2": [117.31890374051923,38.989940666684802],
            "customId": "1002",//停止线ID
            "Inclination":"0",  //倾斜角度（用以控制箭头图标的平行四边形倾斜度）
            "customProperties": {  //停止线自定义属性，供定制化功能拓展使用，可置空
                "NodeID_c": "A路口",  //可置空
                "PhaseID": "相位1",  //可置空
                "LightID": "信号灯1296"  //可置空
            }
        }
    ]
})
```

[{"id":612,"name":"信控","url":"/profile/upload/2026/02/08/信控\_20260208202123A008.png","type":2,"raw":{"id":612,"fileName":"信控.png","path":"/profile/upload/2026/02/08/信控\_20260208202123A008.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-02-08T20:21:24","createdBy":"admin","updatedAt":"2026-02-08T20:21:24","updatedBy":"admin"}}]

#### 成员函数

```javascript
//删除车道停止线
App.TimSignal.DeleteTIMSignal({
    "list": ["12000002884"] // 停止线的customId  ，数组为空时删除全部停止线
})
```

#### 接入信控数据

```javascript
App.TimSignal.ConnectSignalControl({
    "URL":"ws://10.66.8.47:8765"
})
```

数据样例 说明：

1、信控数据通过ws传入，数据形式为json字符串，样例见下方；

2、数据按照路网和相位为单位进行组织，主要的内容包括：本相位的灯色，本相位包含的车道停止线ID和信号灯头ID；

3、建议每秒传入一次全局的灯色状态，传入后，会根据灯色状态自动更新每个车道停止线前的特效颜色，以及对应的信号灯颜色；

4、当数据中断后，会按照最后一个massage设定的倒计时控制灯色，直到倒计时结束，或新的massage被传入。当新的massage被传入后，会立即更新全局状态；

5、车道停止线的id在创建时进行定义，信号灯的id需要在场景制作前进行专门的定义

```javascript
{
	"timestamp": "21401",
	"signalgroup": [
		{
			"junctionid": "1",   //路口id，可置空
			"idtype": "1",   //信号灯ID是否全局唯一，1全局唯一  
			"phase": [
				{
					"phaseid": "1",   //相位id
					"color": "G",  //当前相位灯色 R红色 RF红闪 G绿色 GF绿闪烁 Y黄色 YF黄闪 OFF熄灭
					"turnlanesid": [
						{
							"id": 1001,"text": "文字1WERR"，"lane_type":"s"    //id：停止线ID  ;text：停止线上的文字；lane_type车道类型s直行 r右转 l左转 sr直行右转 sl直行左转 ut掉头  sut左转掉头
						},
						{
							"id": 1002,"text": "文字2WERW"，"lane_type":"s" 
						}
					],
					"lightmodelid": [
						{
							"id": "A","phase": 1 ，  //id：信号灯ID  ;phase：信号灯灯头样式类型：1圆饼；2左箭头；3右箭头；4直行箭头；5掉头箭头；6熄灭

						},
						{
							"id": "B","phase": 1，
						},
						{
							"id": "C","phase": 2，
						}
					],
					"countDown": 102  //本轮灯色倒计时
				},
				{
					"phaseid": "2",
					"color": "Y",
					"turnlanesid": [
						{
							"id": 2001,"text": "文字12323"，"lane_type":"s" 
						},
						{
							"id": 2002,"text": "文字22342"，"lane_type":"s" 
						}
					],
					"lightmodelid": [
						{
							"id": "A","phase": 1
						},
						{
							"id": "B","phase": 1
						},
						{
							"id": "C","phase": 2
						}
					],
					"countDown": 102
				}
			]
		}
	]
}
```

## 路网模型生成

### 通过OpenDrive生成路网模型（id: 1563）

#### 通过OpenDrive生成路网模型

根据opendrive文件自动生成道路场景。

```javascript
const TrafficOdRoad = new App.TrafficODRoad({
    "Online": true, // 是否为离线数据
    "AutoFocus": true, // 加载后自动聚焦至路网
    "Url": "http://10.66.8.99:9090/test.xodr", // 路网地址,支持本地地址和在线地址，本地地址格式：D:/test.xodr ；在线地址格式：http://10.66.8.99:9090/test.xodr
    "Option":"simple_gen",
    "Lon": 116.31,
    "Lat": 31.31,
    "Height": 20000  //路网海拔高度 单位：毫米
})
const res = await App.Scene.Add(TrafficODRoad)
```

[{"id":618,"name":"场景生成","url":"/profile/upload/2026/02/08/场景生成\_20260208202128A014.png","type":2,"raw":{"id":618,"fileName":"场景生成.png","path":"/profile/upload/2026/02/08/场景生成\_20260208202128A014.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-02-08T20:21:28","createdBy":"admin","updatedAt":"2026-02-08T20:21:28","updatedBy":"admin"}}]

#### 成员函数

```javascript
//更新道路场景
TrafficODRoad.Update({
    "Online": true, // 是否为离线数据
    "AutoFocus": true, // 加载后自动聚焦至路网
    "Url": "http://10.66.8.99:9090/test.xodr", // 路网地址,支持本地地址和在线地址，本地地址格式：D:/test.xodr ；在线地址格式：http://10.66.8.99:9090/test.xodr
    "Option":"simple_gen",
    "Lon": 116.31,
    "Lat": 31.31,
    "Height": 20000
})


//删除道路场景
TrafficODRoad.Delete()
```
