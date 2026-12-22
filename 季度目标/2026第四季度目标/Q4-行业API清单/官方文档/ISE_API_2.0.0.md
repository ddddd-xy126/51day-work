# ISE API 2.0.0

> 来源：https://wdpapidoc.51aes.com/apifunc/wdpapi （typeId=3, versionId=102），抓取于 2026-10-27

## 通用事件监听

### 通用事件监听（id: 664）

#### 注册云渲染事件

```javascript
App.Renderer.RegisterEvent([
    {
        name: 'onStopedRenderCloud', func: function (res) {
            // io client disconnect
            // 渲染服务中断 todo
        }
    },
    {
        name: 'onVideoReady', func: function () {
            // 视频流链接成功 todo
        }
    }
])
```

#### 注销云渲染事件

```javascript
App.Renderer.UnRegisterEvent(['onStopedRenderCloud']);
```

#### ∗注册云渲染事件（可重复注册）

```javascript
App.Renderer.RegisterEvents([
	{
        name: 'onStopedRenderCloud', func: (res) => {
            // io client disconnect
            // 渲染服务中断 todo
        }
    },
  	...
]);
```

#### ∗注销重复已注册云渲染事件

```javascript
App.Renderer.UnRegisterEvents(['onStopedRenderCloud']);
```

#### 注册场景事件

```javascript
 await App.Renderer.RegisterSceneEvent([
    {
      name: 'OnWdpSceneIsReady', func: async function (res) {
        // { "event_name": "OnWdpSceneIsReady", "result": { "progress": 100 } }
        if(res.result.progress === 100) {
            // 场景加载完成
        }
      }
    },
    {
      name: 'OnWdpSceneChanged', func: async function (res) {
        // 实体对象操作后回调；
        // res.result --> {added[object]，updated[object]，removed[object]}
      }
    },
    {
      name: 'OnMouseEnterEntity', func: async function (res) {
        // 鼠标滑入实体事件回调; 包含数据信息与实体对象
        //1.15.0支持window鼠标滑入
      }
    },
    {
      name: 'OnMouseOutEntity', func: async function (res) {
        // 鼠标滑出实体事件回调; 包含数据信息与实体对象
        //1.15.0支持window鼠标滑入
      }
    },
    {
      name: 'OnEntityClicked', func: async function (res) {
        // 覆盖物被点击事件回调; 包含数据信息与实体对象
        // 新增triggerType类型，区分左，中，右鼠标事件>=1.15.1
      }
    },
    {
      name: 'OnEntityDbClicked', func: async function (res) {
        // 覆盖物被双击点击事件回调; 包含数据信息与实体对象
      }
    },
    {
      name: 'OnWebJSEvent', func: async function (res) {
        // 接收widnow内嵌页面发送的数据
        // { "event_name": "OnWebJSEvent", "result": { "name": "自定义name", "args": "自定义数据" }}
      }
    },
    {
      name: 'MeasureResult', func: async function (res) {
        // 测量工具数据回调
      }
    },
   {
      name: 'OnMoveAlongPathProcessEvent', func: async function (res) {
        // 支持1.14.0(包含1.14.0)版本以上
        // 覆盖物沿路径移动(节点监测)
      }
    },
   {
      name: 'OnRealTimeVideoEvent', func: async function (res) {
        // 支持1.14.0(包含1.14.0)版本以上
        // 实时视频关闭按钮点击销毁后的事件
      }
    },
    {
      name: 'OnMoveAlongPathEndEvent', func: async function (res) {
        // 覆盖物移动结束信息回调
      }
    },
    {
      name: 'OnCameraMotionStartEvent', func: async function (res) {
        // 相机运动开始信息回调
        // 相机运动回调事件
        /*
          E_API_FocusToEntities：FocusToNodes（相机聚焦nodeId单体）；Focus（相机聚集实体）
          E_API_FocusToAllEntities：FocusToAll（按类型聚焦实体）；
          E_API_FocusToPosition：FlyTo（相机聚焦到坐标点）；
          E_API_CameraStop：stop(停止相机移动/旋转)；
          E_API_FollowEntitiy：Follow（相机跟随实体）；
          E_API_CameraMove：Move（相机移动）；
          E_API_CameraRotate：Rotate（相机旋转）；
          E_API_CameraAround：Around（场景旋转）；
          E_API_PlayCameraRoam：PlayCameraRoam（漫游）；
          E_API_UpdateCamera：SetCameraPose（设置镜头位置）；ResetCameraPose（重置镜头位置）；UpdateCamera（更新镜头位置）；注：只有镜头位置发生变化时才会触发
          E_DeviceInput：CameraStepRotate（相机step旋转）；CameraStepZoom（相机step缩放）；
          */
      }
    },
    {
      name: 'OnCameraMotionEndEvent', func: async function (res) {
        // 相机运动结束信息回调
      }
    },
  {
      name: 'OnCameraRoamingFrame', func: async function (res) {
        // 相机漫游节点事件
      }
    },
    {
      name: 'PickPointEvent', func: async function (res) {
        // 取点工具取点数据回调
      }
    },
    {
      name: 'OnEntitySelectionChanged', func: async function (res) {
        // 实体被选取[框选]、数据回调
      }
    },
    {
      name: 'OnEntityNodeSelectionChanged', func: async function (res) {
        // 模型node选择状态变化数据回调
      }
    },
    {
       name: 'OnEntityReady', func: async function (res) {
           // 3DTilesEntity，WMSEntity，WMTSEntity 加载完成;
           // {success: true, message: '', result: { object: 对象, progress: 100 }}
        }
     },
 
    {
       name: 'OnCreateGeoLayerEvent', func: async function (res) {
           // 用于GisApi； WMS,WMTS 添加 报错回调
        }
     },
    {
       name: 'OnGeoLayerFeatureClicked', func: async function (res) {
           // 用于GisApi；点击实体回调
        }
     }
  ])
```

#### 获取场景事件

```javascript
await App.Renderer.GetRegisterSceneEvent();
```

#### 注销场景事件

```javascript
await App.Renderer.UnRegisterSceneEvent(['OnWdpSceneIsReady']);
```

#### ∗场景事件注册（可重复注册）

```javascript
await App.Renderer.RegisterSceneEvents([
    {
        name: 'OnEntityClicked', func: async function (res) {
            console.log(res)
        }
    }
])
```

#### ∗获取已注册重复注册事件

```javascript
const res = await App.Renderer.GetRegisterSceneEvents();
console.log(res);
```

#### ∗注销已注册重复注册事件

```javascript
await App.Renderer.UnRegisterSceneEvents(['OnEntityClicked'])
```

#### 注册监听错误事件

```javascript
await App.Renderer.RegisterErrorEvent([
	{
     // 配合字段检测使用
      name: 'OnValidateError',
      func: (res) => {
          // 业务代码 
      }
	}
]);
```

#### 注销错误事件

```javascript
await App.Renderer.UnRegisterErrorEvent(['OnValidateError']);
```

#### 关闭云渲染

```javascript
App.Renderer.Stop()
```

#### 设置默认键盘

```javascript
App.System.SetDefaultKeyboard(boolean);
```

#### 设置默认浏览器功能键盘

```javascript
await App.System.SetDefaultBrowserFunctionKeyboard(boolean);
```

## 安装部署

### 部署说明 （id: 672）

#### 1.安装iseapi

```javascript
npm install wdpapi
npm install @wdp-api/ise-api
```

#### 2. 工程中引入IseApi

```javascript
import WdpApi from "wdpapi";
import IseApi from "@wdp-api/ise-api";
```

#### 3. 初始化插件

```javascript
// 设置初始化参数
const config = {
  "id": 'player',
  "url": "https://dtp-api.51aes.com/Renderers/Any/order",
  "order": "27c5520d11545b8d433edcd6dcbe405e",
  "debugMode": "normal",
  "resolution": [1920, 1080],
  "keyboard": {
      "normal": false,
      "func": false
  }
}

// 实例化wdpapi对象
const App = new WdpApi(config);

// 绑定IseApi功能到wdpapi对象
const res = await App.Plugin.Install(IseApi);
console.log(res.result.id)

// 插件卸载
await App.Plugin.Uninstall(res.result.id);
```

#### 4. 初始化ise工程

```javascript
const res = await App.ise.init();
console.log(res)
```

#### 获取版本信息

```javascript
const res = await App.ise.GetVersion();
console.log(res);

{
  "success": true,
  "message": "",
  "result": {
    "IseApiJsSdk": "1.1.0",
    "IseApiScenePlugins": "v1.0.0"
  }
}
```

## 通用行为

### 成员属性（id: 673）

#### 成员函数

```javascript
// 示例
  const obj = new App.ISEHierarchy({...});
  obj.Update(json);
  obj.ISEUpdate(json);
  obj.SetLocation(json);
  obj.SetRotator(json);
  obj.SetScale3d(json);
  obj.SetVisible(boolean);
  obj.SetGround(json);
  obj.SetFocus(json);
  obj.Get();
  obj.Delete();
```

#### Update(jsondata)

用途: 更新Hierarchy实体

参数说明：

```javascript
const jsondata = {
    "location": [121.49373937, 31.25068453, 0],
    "rotator": {
        "pitch": 0, //俯仰角;取值范围[-180~180]
        "yaw": 60, //偏航角;取值范围[-180~180]
        "roll": 0 //翻滚角;取值范围[-180~180]
    },
    "scale3d": [300, 300, 300],
    "bVisible": true
}
```

#### ISEUpdate(jsondata)

用途: 更新ISEHierarchy实体动效

参数说明:

```javascript
const jsondata = {
  "functionName": "SetNodeTransformValue",
  "InfoSource": "WDP", //MAYA; MAX; WDP; DEFAULT
  "data": [
    {
      "NodeID": "20",
      "RotValue": "P=0,Y=45,R=0",
      "LocValue": "X=0,Y=0,Z=0",
      "ScaleValue": ""
    }
  ]
}
```

#### SetLocation(jsondata)

用途: 设置ISEHierarchy实体位置

```javascript
const jsondata = [121.47513832,31.23579513,0]
```

#### SetRotator(jsondata)

用途: 旋转ISEHierarchy实体

```javascript
const jsondata = {
    "pitch": 0, //俯仰角, 参考(-180~180)
    "yaw": 30, //偏航角, 参考(-180~180)
    "roll": 0 //翻滚角, 参考(-180~180)
}
```

#### SetScale3d(jsondata)

用途: 缩放ISEHierarchy实体

```javascript
const jsondata = [200,200,200]; //缩放比例(x,y,z)坐标轴
```

#### SetVisible()

用途: 显隐ISEHierarchy实体

```javascript
boolean() true:显示;false:隐藏
```

#### SetGround(jsondata)

用途: ISEHierarchy实体落地 [选填]

```javascript
const jsondata = {
    "type": "surface", // surface: 表面; ground: 地面; altitude: 海拔
    "offset": 30 // 高度(单位:米)
}
```

#### SetFocus(jsondata )

用途: 聚焦ISEHierarchy实体 [jsondata可选]

```javascript
const jsondata = {
    "rotation": {
        "pitch": -30, //俯仰角, 参考(-90~0)
        "yaw": 0 //偏航角, 参考(-180~180; 0:东; 90:南; -90:北)
    },
    "distanceFactor": 0.7, //参数范围[0.1~1]; 实体占满屏幕百分比
    "flyTime": 1 //过渡时长(单位:秒)
}
```

#### Get()

用途: 获取ISEHierarchy信息

#### Delete()

用途:删除ISEHierarchy实体

## 数据驱动

### 开启/关闭仿真（id: 693）

#### 开启/关闭仿真

本接口用于开启数据驱动仿真模式，所有需要接入数据驱动运动的动态实体都需要调用本接口后，数据驱动才会生效

```javascript
async function SimControlAPI () {
  const jsondata = {
    "simControlEnum": "START"  //START: 启动仿真; STOP: 停止仿真
  }

  const res = await App.ise.SimControl(jsondata);
  console.error('SimControlAPI::: ', res)

}
```

### 车辆/行人动态实体（id: 694）

#### 动态实体 ISEDynamicEntity

本接口用于创建可被数据驱动的动态实体,用于驱动的数据通过连接外部数据服务获取,通过动态实体的EID对接数据.

```javascript
new App.ISEDynamicEntity({ ... })
```

#### 添加实体

```javascript
async function ISEDynamicEntity () {
  const entityObj = new App.ISEDynamicEntity({
    "location": [121.46459256,31.24947232,14],
    "rotator": {
      "pitch": 0, //俯仰角, 参考(-180~180)
      "yaw": 0, //偏航角, 参考(-180~180)
      "roll": 0 //翻滚角, 参考(-180~180)
    },
    "scale3d": [50, 50, 50],
    "seedId": "11cf4fabacb485caaa58ec8b1362047d" //从DaaS中获取
  });

  const res = await App.Scene.Add(entityObj);
  console.log(res)
}
```

#### 更新实体

```javascript
async function ISEDynamicEntity () {
  const jsondata = {
    "functionName": "SetSpeed",
    "dataStr": 100
  }

  await entityObj.Update(jsondata);

}
```

#### 参数描述

SetSpeed：控制车和人的速度

SetLeftRight：控制前轮转向方向; 取值范围:[-1, 1]

### 飞机动态实体（id: 695）

#### 动态实体 ISEAircraftEntity

本接口用于创建可被数据驱动的动态实体,用于驱动的数据通过连接外部数据服务获取,通过动态实体的EID对接数据.

```javascript
new App.ISEAircraftEntity({ ... })
```

#### 添加实体

```javascript
async function ISEAircraftEntity() {
  const entityObj = new App.ISEAircraftEntity({
    "location": [121.46459256,31.24947232,14],
    "rotator": {
      "pitch": 0, //俯仰角, 参考(-180~180)
      "yaw": 0, //偏航角, 参考(-180~180)
      "roll": 0 //翻滚角, 参考(-180~180)
    },
    "scale3d": [20, 20, 20],
    "seedId": "25358d980590ac1ef9f1b5c9cb3da124" //从DaaS中获取
  });

  const res = await App.Scene.Add(entityObj);
  console.log(res)
}
```

#### 更新实体

```javascript
async function ISEAircraftEntity() {
  const jsondata = {
    "functionName": "SetLeftRight",
    "dataStr": 1
  }

  await entityObj.Update(jsondata);

}
```

#### 参数描述

|  |  |  |
| --- | --- | --- |
| **更新事件** | **取值范围** | **描述** |
| SetIsEngineOn | true:启动; false:停止 | 控制飞机引擎启动 |
| SetLeftRight | [-1, 1] | 控制尾翼转向方向 |
| SetGearUp | [0, 100] | 控制飞机起落架; 其中"0"为完全放下起落架 |
| SetUpDown | [-1, 1] | 控制飞机升降舵上下偏转; ; 其中"1"为完全向上 |
| SetSpoliers | [0, 1] | 控制飞机扰流板起落; 其中"1"为完全抬起 |
| SetFlaps | [0, 1] | 控制飞机襟翼前后滑动; 其中"1"为滑到最前 |

### 静态实体（id: 696）

#### 静态实体 StaticModel

本接口用于创建可被数据驱动的动态实体，用于驱动的数据通过连接外部数据服务获取，通过动态实体的EID对接数据。

```javascript
new App.ISEStaticEntity({ ... })
```

```javascript
async function ISEStaticEntity () {
  const entityObj = new App.ISEStaticEntity({
    "location": [121.48492776,31.23886632,28],
    "rotator": {
      "pitch": 0, //俯仰角, 参考(-180~180)
      "yaw": 0, //偏航角, 参考(-180~180)
      "roll": 0 //翻滚角, 参考(-180~180)
    },
    "scale3d": [10, 10, 10],
    "seedId": "12cf4fabacb485caaa58ec8b1362047d" //从DaaS中获取
  });

  const res = await App.Scene.Add(entityObj);
  console.log(res)

}
```

### 显隐实体（id: 697）

#### 显隐实体

```javascript
async function SetVisible () {
  // true: 显示; false: 隐藏

  // 示例：显隐 动态实体 DynamicModel
  // entityObj 为 new App.DynamicModel({...}) 时创建的对象;

  await entityObj.SetVisible(false);

}
```

## 数据服务连接

### Socket服务连接（id: 698）

#### 连接Socket服务器

本接口用于连接外部Socket服务器

```javascript
async function SocketConnect () {
  const jsondata = {
    "iP": "ws://172.31.10.55",
    "port": "3001"
  }

  const res = await App.ise.SocketConnect(jsondata);
  console.error('socketConnect::: ', res)

}
```

#### 断开Socket服务器

本接口用于断开外部Socket服务器连接

```javascript
async function SocketDisconnect () {
  const jsondata = {
    "bClose": true
  }

  const res = await App.ise.SocketDisconnect(jsondata);
  console.error('socketDisconnect::: ', res)

}
```

#### 向Socket服务器发送数据

本接口用于向外部Socket服务器发送数据

```javascript
async function SocketSendMsg () {
  const jsondata = {
    "sendMsg": "hello world"
  }

  const res = await App.ise.SocketSendMsg(jsondata);
  console.error('socketSendMsg::: ', res)

}
```

### MQTT服务连接（id: 699）

#### MQTT服务连接

本接口用于连接外部MQTT服务器

```javascript
async function MQTTConnect () {
    const jsondata = {
        "clientname": "mqttclient",
        "ip": "172.31.10.55",
        "port": 3883,
        "username": "server",
        "password": "123456",
        "keepalive": 5
    }

    const res = await App.ise.MQTTConnect(jsondata);
    console.log('MQTTConnect::: ', res)

}
```

#### 断开MQTT服务器

本接口用于断开外部MQTT服务器连接

```javascript
async function MQTTDisconnect () {
    const jsondata = {
      "bClose": true
    }

    const res = await App.ise.MQTTDisconnect(jsondata);
    console.log('MQTTDisconnect::: ', res)

}
```

#### 发布

本接口用于发布MQTT Topic

```javascript
async function MQTTPublish () {
    const jsondata = {
    "index": 0,
    "topic": "",
    "sendMsg": "",
    "qos": 0,
    "retain": false
    }

    const res = await App.ise.MQTTPublish(jsondata);
    console.log('MQTTPublish::: ', res)

}
```

#### 订阅

本接口用于订阅MQTT Topic

```javascript
async function MQTTSubscribe () {
    const jsondata = {
    "index": 0,
    "topic": "simulation-track",
    "qos": 0
    }

    const res = await App.ise.MQTTSubscribe(jsondata);
    console.log('MQTTSubscribe::: ', res)

}
```

#### 取消订阅

本接口用于取消订阅MQTT Topic

```javascript
async function MQTTUnsubscribe () {
    const jsondata = {
    "index": 0,
    "topic": "simulation-track",
    }

    const res = await App.ise.MQTTUnsubscribe(jsondata);
    console.log('MQTTUnsubscribe::: ', res)

}
```

## 仿真可视化

### 热力仿真可视化（id: 700）

#### 热力仿真可视化 VTKHeatMap

接入仿真数据，在场景中加载仿真可视化结果

```javascript
new App.VTKHeatMap({ ... })
```

#### 添加实体

```javascript
async function VTKHeatMap () {
  const entityObj = new App.VTKHeatMap({
    "location": [121.46167642,31.23974262,37],
    "rotator": {
      "pitch": 0, //俯仰角, 参考(-180~180)
      "yaw": 0, //偏航角, 参考(-180~180)
      "roll": 0 //翻滚角, 参考(-180~180)
    },
    "scale3d": [1, 1, 1]
  });

  const res = await App.Scene.Add(entityObj);
  console.log(res);

}
```

#### 更新实体

```javascript
async function VTKHeatMap () {
  const jsondata = {
    "value": {
      "aesLeaseID": "283dcae12f70b7a538bd67da4f634779",
      "startSim": 1, //1:启用仿真; 0:卸载仿真数据
      "startIndex": 1, //启用仿真的开始序列编号
      "lerpRate": 4, //仿真过渡速率; 默认1为1倍速,最高8倍速
      "heatMapMatType": 1, //热力效果; 0:等值线,1:正常热力
      "heatMapBlur": 0.0001, //热力模糊效果参数
      "dataMin": 0, //热力数据最小值
      "dataMax": 5, //热力数据最大值
      "positionX": "121.50066906", //热力位置
      "positionY": "31.24047415",
      "positionZ": 1,
      "rotationYaw": 0, //热力旋转
      "scaleX": 2000, //热力比例
      "scaleY": 2000
    }
  }

  await entityObj.Update(jsondata);

}
```

|  |  |
| --- | --- |
| **参数** | **描述** |
| aesLeaseID | 资源上传到aeslease后生成的assetID |
| startSim | 1:启用仿真; 0:卸载仿真数据 |
| startIndex | 加载流场文件的序列编号 |
| lerpRate | 仿真过渡速率; 默认1为1倍速,最高8倍速 |
| heatMapMatType | 热力效果; 0:等值线,1:正常热力 |
| heatMapBlur | 热力模糊效果参数 |
| dataMax | 热力数据最大值 |
| dataMin | 热力数据最小值 |
| positionX | 位置 |
| positionY |  |
| positionZ |  |
| rotationYaw | 流场旋转 |
| scaleX | 缩放比例 |
| scaleY |  |

[{"id":428,"name":"热力仿真","url":"/profile/upload/2025/11/28/热力仿真\_20251128140525A030.png","type":2,"raw":{"id":428,"fileName":"热力仿真.png","path":"/profile/upload/2025/11/28/热力仿真\_20251128140525A030.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2025-11-28T14:05:25","createdBy":"admin","updatedAt":"2025-11-28T14:05:25","updatedBy":"admin"}}]

### 体渲染仿真可视化（id: 701）

#### 体积模拟 VTKVolume

接入体渲染数据，在场景中可视化体渲染

```javascript
new App.VTKVolume({ ... })
```

#### 添加实体

```javascript
async function VTKVolume () {
  const entityObj = new App.VTKVolume({
    "location": [121.46825006,31.24282015,46],
    "rotator": {
      "pitch": 0, //俯仰角, 参考(-180~180)
      "yaw": 0, //偏航角, 参考(-180~180)
      "roll": 0 //翻滚角, 参考(-180~180)
    },
    "scale3d": [1, 1, 1]
  });
  const res = await App.Scene.Add(entityObj);
  console.log(res);

}
```

#### 更新实体

```javascript
async function VTKVolume () {
  const jsondata = {
    "value": {
      "aesLeaseID": "5d62113474276d0ee556fde3d8cea5ec",
      "startVT": 1, //1:加载体积模拟; 0:关闭体积模拟
      "autoLerp": 1, //1:启动过渡模拟
      "lerpPercent": 0.2, //过渡模拟开始的百分比,取值范围[0~1]
      "positionX": "121.48305565", //设置体渲染模型,对应的位置xyz
      "positionY": "31.21878332",
      "positionZ": 1000,
      "rotationX": 0, //设置体渲染模型,对应的旋转roll pitch yaw
      "rotationY": 0,
      "rotationZ": 0,
      "scaleX": 300, //设置体渲染模型的比例
      "scaleY": 300,
      "scaleZ": 300
   }
  }

  await entityObj.Update(jsondata);

}
```

#### 参数描述:

|  |  |
| --- | --- |
| **参数** | **描述** |
| aesLeaseID | 资源上传到aeslease后生成的assetID |
| startVT | 1:加载体积模拟; 0:关闭体积模拟 |
| autoLerp | 1:启动过渡模拟 |
| lerpPercent | 过渡模拟开始的百分比,取值范围[0~1] |
| positionX | 位置 |
| positionY |  |
| positionZ |  |
| rotationX | 设置体渲染模型,对应的旋转roll pitch yaw |
| rotationY |  |
| rotationZ |  |
| scaleX | 设置体渲染模型的比例 |
| scaleY |  |
| scaleZ |  |

[{"id":427,"name":"体渲染","url":"/profile/upload/2025/11/28/体渲染\_20251128140525A029.png","type":2,"raw":{"id":427,"fileName":"体渲染.png","path":"/profile/upload/2025/11/28/体渲染\_20251128140525A029.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2025-11-28T14:05:25","createdBy":"admin","updatedAt":"2025-11-28T14:05:25","updatedBy":"admin"}}]

### 流场仿真可视化（id: 702）

#### 流场模拟 VTKFlow

接入流场数据，在场景中加载流场仿真结果

```javascript
new App.VTKFlow({ ... })
```

#### 添加实体

```javascript
async function VTKFlow () {
  const entityObj = new App.VTKFlow({
    "location": [121.48075092,31.22016134,43],
    "rotator": {
      "pitch": 0, //俯仰角, 参考(-180~180)
      "yaw": 0, //偏航角, 参考(-180~180)
      "roll": 0 //翻滚角, 参考(-180~180)
    },
    "scale3d": [1, 1, 1]
  });

  const res = await App.Scene.Add(entityObj);
  console.log(res)

}
```

#### 更新实体

```javascript
async function VTKFlow () {
  const jsondata = {
    "value": {
      "aesLeaseID": "5d62113474276d0ee556fde3d8cea5ec",
      "startSim": 1, //1:启用仿真, 0:卸载仿真数据
      "startIndex": 1, //加载流场文件的序列编号
      "flowFieldType": 0, //流场效果:0:流线, 1:箭头
      "flowSpeed": 5, //流场流动速度
      "flowElemDensity": 600,  //流场例子密度
      "dataMax": 5, //数据最大值
      "dataMin": 0, //数据最小值
      "positionX": "121.47466479", //流场位置
      "positionY": "31.22685907",
      "positionZ": 3000,
      "rotationYaw": 0, //流场旋转
      "scaleX": 1200,  //流场缩放比例
      "scaleY": 1200
    }
  }

  await entityObj.Update(jsondata);

}
```

#### 参数描述:

|  |  |
| --- | --- |
| **参数** | **描述** |
| aesLeaseID | 资源上传到aeslease后生成的assetID |
| startSim | 1:启用仿真, 0:卸载仿真数据 |
| startIndex | 加载流场文件的序列编号 |
| flowFieldType | 流场效果:0:流线, 1:箭头 |
| flowSpeed | 流场流动速度 |
| flowElemDensity | 流场例子密度 |
| dataMax | 数据最大值 |
| dataMin | 数据最小值 |
| positionX | 位置 |
| positionY |  |
| positionZ |  |
| rotationYaw | 流场旋转 |
| scaleX | 缩放比例 |
| scaleY |  |

### 有限元仿真可视化（id: 703）

#### 有限元模拟 VTKCFD

接入有限元仿真数据，在场景中加载有限元仿真结果

```javascript
new App.VTKCFD({ ... })
```

#### 添加实体

```javascript
async function VTKCFD () {
  const entityObj = new App.VTKCFD({
    "location": [121.47960801,31.24518165,34],
    "rotator": {
      "pitch": 0, //俯仰角, 参考(-180~180)
      "yaw": 0, //偏航角, 参考(-180~180)
      "roll": 0 //翻滚角, 参考(-180~180)
    },
    "scale3d": [1, 1, 1]
  });

  const res = await App.Scene.Add(entityObj);
  console.log(res);

}
```

#### 更新实体

```javascript
async function VTKCFD () {
  const jsondata = {
    "value": {
      "aesLeaseID": "407d9a03e90a047065dc2764b8359415",
      "startSim": 1, // 0:清除有限元数据,1:按给定的属性和时间两个字段,显示有限元效果,2:重置效果.
      "attributeFields": "P",  //参数(U: alpha.water; epsilon; k: nut; p: p_rgh)
      "timeFields": 0,  //有限元时间字段
      "positionX": "121.4872379", //设置有限元位置
      "positionY": "31.24393473",
      "positionZ": 5000,
      "rotationX": 0,  //设置有限元旋转
      "rotationY": 0,
      "rotationZ": 0
    }
  }

  await entityObj.Update(jsondata);

}
```

#### 参数描述:

|  |  |
| --- | --- |
| **参数** | **描述** |
| aesLeaseID | 资源上传到aeslease后生成的assetID |
| startSim | 0:清除有限元数据,1:按给定的属性和时间两个字段,显示有限元效果,2:重置效果. |
| attributeFields | 参数(U: alpha.water; epsilon; k: nut; p: p\_rgh) |
| timeFields | 有限元时间字段 |
| positionX | 位置 |
| positionY |  |
| positionZ |  |
| rotationX | 设置点云模型,对应的旋转roll pitch yaw |
| rotationY |  |
| rotationZ |  |

[{"id":432,"name":"有限元仿真1","url":"/profile/upload/2025/11/28/有限元仿真1\_20251128142152A034.png","type":2,"raw":{"id":432,"fileName":"有限元仿真1.png","path":"/profile/upload/2025/11/28/有限元仿真1\_20251128142152A034.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2025-11-28T14:21:52","createdBy":"admin","updatedAt":"2025-11-28T14:21:52","updatedBy":"admin"}}]

#### 剖切操作

对有限元开启/关闭剖切操作

```javascript
async function VTKCFDSection () {
  const jsondata = {
    "sectionOperation": 1,  //0:禁用剖切; 1:启用剖切; 2:隐藏剖切； 3:显示剖切
    "sectionMode": 1  // 0:剖切, 1:切片
  }

  await cache.get('vtkcfd').Update(jsondata);

}
```

[{"id":434,"name":"有限元仿真2","url":"/profile/upload/2025/11/28/有限元仿真2\_20251128142152A036.png","type":2,"raw":{"id":434,"fileName":"有限元仿真2.png","path":"/profile/upload/2025/11/28/有限元仿真2\_20251128142152A036.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2025-11-28T14:21:52","createdBy":"admin","updatedAt":"2025-11-28T14:21:52","updatedBy":"admin"}}]

### 点云可视化（id: 705）

#### 点云模拟 VTKLidarPoints

接入点云数据，在场景中加载点云结果

```javascript
new App.VTKLidarPoints({ ... })
```

#### 添加实体

```javascript
async function VTKLidarPoints () {
  const entityObj = new App.VTKLidarPoints({
    "location": [121.48059233,31.25003061,58],
    "rotator": {
      "pitch": 0, //俯仰角, 参考(-180~180)
      "yaw": 0, //偏航角, 参考(-180~180)
      "roll": 0 //翻滚角, 参考(-180~180)
    },
    "scale3d": [1, 1, 1]
  });

  const res = await App.Scene.Add(entityObj);
  console.log(res);

}
```

#### 更新实体

```javascript
async function VTKLidarPoints () {
  const jsondata = {
    "value": {
      "aesLeaseID": "5d62113474276d0ee556fde3d8cea5ec",
      "startLP": 1,//1:启动点云模拟; 0:关闭点云模拟
      "EmissiveIntensity": 1, //点云效果渲染强度
      "positionX": "121.46721402",  //设置点云模型,对应的位置x y z
      "positionY": "31.23932888",
      "positionZ": 3000,
      "rotationX": 0, //设置点云模型,对应的旋转roll pitch yaw
      "rotationY": 0,
      "rotationZ": 0,
      "scaleX": 3,//设置体渲染模型的比例
      "scaleY": 3,
      "scaleZ": 3
    }
  }

  await entityObj.Update(jsondata);

}
```

#### 参数描述:

|  |  |
| --- | --- |
| **参数** | **描述** |
| aesLeaseID | 资源上传到aeslease后生成的assetID |
| startLP | 1:启动点云模拟; 0:关闭点云模拟 |
| EmissiveIntensity | 点云效果渲染强度 |
| positionX | 位置 |
| positionY |  |
| positionZ |  |
| rotationX | 设置点云模型,对应的旋转roll pitch yaw |
| rotationY |  |
| rotationZ |  |
| scaleX | 缩放比例 |
| scaleY |  |
| scaleZ |  |

[{"id":435,"name":"点云可视化","url":"/profile/upload/2025/11/28/点云可视化\_20251128142152A037.png","type":2,"raw":{"id":435,"fileName":"点云可视化.png","path":"/profile/upload/2025/11/28/点云可视化\_20251128142152A037.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2025-11-28T14:21:53","createdBy":"admin","updatedAt":"2025-11-28T14:21:53","updatedBy":"admin"}}]

### 动态网格仿真可视化（id: 706）

#### 动态网格仿真可视化 VTKDynamicMesh

接入动态网格数据，在场景中加载动态网格可视化结果

```javascript
new App.VTKDynamicMesh({ ... })
```

#### 添加实体

```javascript
async function VTKDynamicMesh() {
  const entityObj = new App.VTKDynamicMesh({
    "location": [121.46167642,31.23974262,37],
    "rotator": {
      "pitch": 0, //俯仰角, 参考(-180~180)
      "yaw": 0, //偏航角, 参考(-180~180)
      "roll": 0 //翻滚角, 参考(-180~180)
    },
    "scale3d": [1, 1, 1]
  });

  const res = await App.Scene.Add(entityObj);
  console.log(res);

}
```

#### 更新实体

```javascript
async function VTKDynamicMesh() {
  const jsondata = {
    "value": {
      "aesLeaseID": "5d62113474276d0ee556fde3d8cea5ec",
      "startSim": 1, //1:启用仿真, 0:卸载仿真数据
      "startIndex": 1, //启用仿真的开始序列编号
      "lerpRate": 1, //仿真过渡速率,默认1为1倍速,最高8倍速
      "matType": 6, //几何体材质编号:0-6,提供了7种.
      "positionX": "121.46924221", //几何体位置
      "positionY": "31.24708735",
      "positionZ": 100,
      "rotationYaw": 0, //几何体平面旋转
      "scaleX": 2000, //几何体缩放比例.
      "scaleY": 2000
    }
  }

  await entityObj.Update(jsondata);

}
```

#### 参数描述:

|  |  |
| --- | --- |
| **参数** | **描述** |
| aesLeaseID | 资源上传到aeslease后生成的assetID |
| startSim | 1:启用仿真, 0:卸载仿真数据 |
| startIndex | 1: 根据上传的数据, 选择仿真模拟的数据编号 |
| lerpRate | 仿真过渡速率,默认1为1倍速,最高8倍速 |
| matType | 几何体材质编号:0-6,提供了7种. |
| positionX | 位置 |
| positionY |  |
| positionZ |  |
| scaleX | 缩放比例 |
| scaleY |  |
| rotationYaw | 几何体平面旋转 |

[{"id":436,"name":"动态网格","url":"/profile/upload/2025/11/28/动态网格\_20251128142153A038.png","type":2,"raw":{"id":436,"fileName":"动态网格.png","path":"/profile/upload/2025/11/28/动态网格\_20251128142153A038.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2025-11-28T14:21:53","createdBy":"admin","updatedAt":"2025-11-28T14:21:53","updatedBy":"admin"}}]

## 动画特效

### 动画特效（id: 707）

#### 特效 ISEParticle

```javascript
new App.ISEParticle({ ... })
```

#### 添加实体

```javascript
async function ISEParticle() {
  const entityObj = new App.ISEParticle({
    "location": [121.46167642,31.23974262,37],
    "rotator": {
      "pitch": 0, //俯仰角, 参考(-180~180)
      "yaw": 0, //偏航角, 参考(-180~180)
      "roll": 0 //翻滚角, 参考(-180~180)
    },
    "scale3d": [20, 20, 20],
    "seedId": "dad17879285fd2d9d50e9dcce9096445",
    "bActive": true,
    "speed": 3
  });

  const res = await App.Scene.Add(entityObj);
  console.log(res);

}
```

#### 成员函数

```javascript
// 示例
  const obj = new App.ISEParticle({...});
  obj.Update(json);
  obj.SetRotator(json);
  obj.SetScale3d(json);
  obj.SetVisible(boolean);
  obj.Get();
  obj.Delete();
  obj.onClick(ev => {
    const newObj = ev.result.object;
    console.log(ev);
  })
```

#### Update(data)

用途：更新ISEParticle实体

参数说明：

```javascript
data() 同Add中的参数
```

#### SetRotator(jsondata)

用途：旋转ISEParticle实体

```javascript
const jsondata = {
    "pitch": 0, //俯仰角, 参考(-180~180)
    "yaw": 30, //偏航角, 参考(0正北, -180~180)
    "roll": 0 //翻滚角, 参考(-180~180)
}
```

#### SetScale3d(jsondata)

用途：缩放ISEParticle实体

```javascript
const jsondata = [200,200,200]; //缩放比例(x,y,z)坐标轴
```

#### SetVisible()

用途：显隐ISEParticle实体

```javascript
boolean() true:显示；false：隐藏
```

#### Get()

用途：获取ISEParticle信息

#### Delete()

用途：删除ISEParticle实体

#### 事件

#### onClick()

#### onMouseEnter()

#### onMouseOut()

## 结构模型

### 全局设置（id: 708）

#### 激活所有模型

```javascript
/**
* @param boolean true: 激活; false: 反激活
* 激活后: 构件聚焦、构件显隐、构件高亮等行为才会生效
*/

await App.ise.ISEHierarchy.ActiveAll(true);
```

#### 构件点击行为

```javascript
/**
* @param 参数一: true: 点击构件高亮, false: 点击构件不高亮,
* @param 参数二: true: 点击构件隐藏, false: 点击构件不隐藏,
*/

await App.ise.ISEHierarchy.SetNodeClickEvent(true, false);
```

#### 构件点击响应

```javascript
/**
* @param {boolean} isOpen 开启获取点击构件的nodeId; 参数: true, false
* @param {boolean} highlight 点击构件是否高亮; 参数: true, false
*/

await App.ise.ISEHierarchy.SetNodeClickEnable(true, false);

// 接收示例:
await App.Renderer.UnRegisterSceneEvents(['OnComponentClicked']);
await App.Renderer.RegisterSceneEvents([
  {
    name: 'OnComponentClicked', func: ({ result }) => {
      console.log('nodeId::: ', result.nodeId, result)
    }
  }
])
```

#### 设置构件高亮样式

```javascript
/**
* @param color: HEX颜色值
* @param opacity: 透明度 默认0.5
*/

await App.ise.ISEHierarchy.SetNodeDefaultHighLightStyle(color: string, opacity?: number);
```

#### 获取构件高亮样式

```javascript
await App.ise.ISEHierarchy.GetNodeDefaultHighLightStyle();
```

#### 清除构件高亮

```javascript
await App.ise.ISEHierarchy.ClearNodeHighLight();
```

### 结构模型（id: 709）

#### 结构模型 ISEHierarchy

```javascript
new App.ISEHierarchy({ ... })
```

结构模型相关API用于支持零件级数据驱动，用户可自行在WDP编辑器上传带层级结构关系的模型，使用ISEAPI接入第三方数据服务并对这些模型进行零件级的数据驱动。详细流程请参考下图:

[{"id":438,"name":"结构模型","url":"/profile/upload/2025/11/28/结构模型\_20251128143730A040.png","type":2,"raw":{"id":438,"fileName":"结构模型.png","path":"/profile/upload/2025/11/28/结构模型\_20251128143730A040.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2025-11-28T14:37:30","createdBy":"admin","updatedAt":"2025-11-28T14:37:30","updatedBy":"admin"}}]

#### 添加实体

```javascript
const entityObj = new App.ISEHierarchy({
    "location": [121.46167642, 31.23974262, 37],
    "rotator": {
        "pitch": 0, //俯仰角, 参考(-180~180)
        "yaw": 0, //偏航角, 参考(-180~180)
        "roll": 0 //翻滚角, 参考(-180~180)
    },
    "scale3d": [120, 120, 120],
    "seedId": "2c2787f56bf19d1b927312cd29cad658"
});

const { success, result } = await App.Scene.Add(entityObj);

const isehierarchyObj = result.object //按业务需求 缓存对象
```

#### 激活模型

```javascript
/**
* @param boolean true: 激活; false: 反激活
* 激活后动效才可生效
*/

await isehierarchyObj.Active(true);
```

#### 通过Label获取Node

```javascript
const jsondata = [
    {
        "obj": cache.get('isehierarchy'),
        "node": [
            "fangkuai1",
            "NONE18_Merge",
            "NONE21_Merge",
            "NONE17_Merge",
            "NONE22_Merge",
            "NONE20_Merge"
        ]
    }
]

const res = await App.ise.GetNodeByLabel(jsondata);
console.log(res);
```

#### 通过Node分离可变换的层级

```javascript
const jsondata = [
    {
        "obj": cache.get('isehierarchy'),
        "node": [
            "18",
            "21",
            "17",
            "22"
        ]
    }
]

const res = await App.ise.CreateTransformNodes(jsondata);
console.log(res);
```

#### 通过Label分离可变换的层级

```javascript
const jsondata = [
    {
        "obj": cache.get('isehierarchy'),
        "node": [
            "fangkuai1",
            "NONE18_Merge",
            "NONE21_Merge",
            "NONE17_Merge",
            "NONE22_Merge",
            "NONE20_Merge"
        ]
    }
]

const res = await App.ise.CreateTransformNodesbyLabel(jsondata);
console.log(res);
```

#### 拆分指定模型所有Node节点

```javascript
const res = await App.ise.CreateTransformNodesbyLabel(cache.get('isehierarchy'));
console.log(res);
```

#### 复原已分离的层级

```javascript
const jsondata = [cache.get('isehierarchy')];
const res = await App.ise.ResetTransformNodes(jsondata);
console.log(res);
```

#### 启用ISEGizmo

```javascript
/**
* @param {boolean} true: 启用Gizmo; false: 关闭Gizmo
* @param {boolean} true: 组件Gizmo; false: 整体Gizmo
* @param {string} 选取类型: Interface, InterfaceCondition, InterfaceTag, All
* 点击模型即可进行Gizmo操作
*/

await App.ise.ISEGimzoActive(true, false, "interface");
```

#### 模型组件Gizmo

```javascript
/**
* 通过NodeId指定模型组件Gizmo
* 操作方式: 模型激活, 拆分, 开启gizmo, 最后调用GizmoFocus
*/

await cache.get('isehierarchy').ISEGizmoFocusbyNodeId("19");

await App.Renderer.UnRegisterSceneEvents(['OnHiEntityNodedChangedEvent']);
await App.Renderer.RegisterSceneEvents([
  {
    name: 'OnHiEntityNodedChangedEvent', func: ({result}) => {
      console.log('OnComponentClicked', result)
    }
  }
])
```

### 结构模型操作（id: 710）

#### 获取模型列表

```javascript
/**
* 查询daas服务中上传的模型
* @param keyword [可选] 搜索关键词, 模糊搜索, 大小写敏感
* @param pager 分页配置 [可选] pageSize: 分页大小(默认: 20), pageNumber: 当前页面, fetchAll: 获取全量数据, 可选; 默认: false
*/

const { success,result } = await App.ise.ISEHierarchy.GetModelList(keyword: string, { pageSize: number, pageNumber: number, fetchAll: boolean });
console.log(result);

// 出参示例
{
  "result": {
    "data": [
      {
        "assetId": "616af7dd4009cedb80a1b1b004683e2d",
        "assetName": "soldier",
        "ext": "fbx",
        "seedId": "9527ea18cc6c9052d664d6d732518a3c",
        "size": 1225795,
        "type": "model",
        "version": "0.0.1"
      },
      {
        "assetId": "f8a324bff12590fb26693c87f0121466",
        "assetName": "jixiebitest3",
        "ext": "fbx",
        "seedId": "2c2787f56bf19d1b927312cd29cad658",
        "size": 49471091,
        "type": "model",
        "version": "0.0.1"
      }
    ],
    "total": 33,
    "totalPage": 11,
    "pageNumber": 1
  },
  "success": true
}
```

#### 获取构件树

```javascript
/**
* 默认获取根节点下面所有一级子节点
* @param nodeId [可选] 构件节点id
* @param pager 分页配置 [可选] pageSize: 分页大小, pageNumber: 当前页面, , fetchAll: 获取全量数据, 可选; 默认: true
*/

await isehierarchyObj.GetNodeTree('', { pageSize: 5, pageNumber: 1, fetchAll: false });

// 出参示例
{
    "result": [
        {
            "nodeId": "21",
            "nodeLabel": "zhuozi",
            "orgid": "38",
            "isLeaf": true,
            "level": 1
        },
        {
            "nodeId": "22",
            "nodeLabel": "huakuai",
            "orgid": "39",
            "isLeaf": true,
            "level": 1
        }
    ],
    "success": true
}

// 通过nodeId GetNodeTree
await isehierarchyObj.GetNodeTree("27");

// 出参示例
{
    "result": [
        {
            "nodeId": "16",
            "nodeLabel": "qianduan1",
            "orgid": "40",
            "isLeaf": true,
            "level": 2
        },
        {
            "nodeId": "17",
            "nodeLabel": "qianduan_zuo1",
            "orgid": "41",
            "isLeaf": true,
            "level": 2
        }
    ],
    "success": true
}

// 通过分页GetNodeTree
await isehierarchyObj.GetNodeTree('', { pageSize: 2, pageNumber: 1 });

// 出参示例
{
  "result": {
    "data": [
      {
        "nodeId": "21",
        "nodeLabel": "zhuozi",
        "orgid": "38",
        "isLeaf": true,
        "level": 1
      },
      {
        "nodeId": "22",
        "nodeLabel": "huakuai",
        "orgid": "39",
        "isLeaf": true,
        "level": 1
      }
    ],
    "total": 9,
    "totalPage": 1,
    "pageNumber": 1
  },
  "success": true
}
```

#### 获取构件树ByNodeId

```javascript
/**
* 获取当前节点的所有父级节点以及子节点
* @param nodeId 父级节点会自动获取同级节点, 同级节点不包含它的子节点
* @returns 当前节点的子节点: 如果有则自动获取
*/

await isehierarchyObj.GetNodeTreeById(nodeId: string);

// 出参示例:
{
    "result": {
        "nodeId": "2762",
        "nodeLabel": "House222",
        "orgid": "0",
        "isLeaf": false,
        "children": [
            {
                "nodeId": "2747",
                "nodeLabel": "西-1F（-6_05）",
                "orgid": "0",
                "isLeaf": false,
                "level": 1
            },
            {
                "nodeId": "2748",
                "nodeLabel": "东-1F顶（-3_8）",
                "orgid": "0",
                "isLeaf": false,
                "level": 1,
                "children": [
                    {
                        "nodeId": "2687",
                        "nodeLabel": "OST_Walls",
                        "orgid": "0",
                        "isLeaf": false,
                        "level": 2
                    },
                    {
                        "nodeId": "2688",
                        "nodeLabel": "OST_Windows",
                        "orgid": "0",
                        "isLeaf": false,
                        "level": 2
                    }
                ]
            },
            {
                "nodeId": "2749",
                "nodeLabel": "Other",
                "orgid": "0",
                "isLeaf": false,
                "level": 1
            }
        ]
    },
    "success": true
}
```

#### 构件树搜索

```javascript
/**
* 返回的是树形结构
* @param keyword 关键词, 模型搜索, 大小写敏感, 支持构件名称, 构件节点id
* @returns 返回全部父节点与同级节点，当前节点的子节点
*/

await isehierarchyObj.GetNodeTreeBySearch(keyword: string);

// 出参示例:
{
  "result": {
    "data": [
      {
        "nodeId": "2747",
        "nodeLabel": "西-1F（-6_05）",
        "orgid": "0",
        "isLeaf": false,
        "level": 1
      },
      {
        "nodeId": "2748",
        "nodeLabel": "东-1F顶（-3_8）",
        "orgid": "0",
        "isLeaf": false,
        "level": 1
      }
    ],
    "keys": [
      "2748" // 节点id
    ]
  },
  "success": true
}
```

#### 构件列表搜索

```javascript
/**
* 返回的是列表结构
* @param keyword 关键词, 模型搜索, 大小写敏感
* @returns 返回节点及路径信息, 包含父节点与同级
* @param { pageSize: number, pageNumber: number, fetchAll: boolean } pager 分页配置 [可选] pageSize: 分页大小, pageNumber: 当前页面, fetchAll: 获取全量数据, 可选; 默认: true
*/

await isehierarchyObj.GetNodeListBySearch(keyword: string,  { pageSize: number, pageNumber: number, fetchAll: boolean });

// 出参示例:
{
  "result": [
    {
      "nodeId": "1051",
      "nodeLabel": "铝合金双扇带亮子平开窗___MLC-t3b",
      "orgid": "688597",
      "isLeaf": true,
      "path": "House222,西区连廊（+1_5）,OST_Windows,铝合金双扇带亮子平开窗,铝合金双扇带亮子平开窗___MLC-t3b"
    },
    {
      "nodeId": "1135",
      "nodeLabel": "装饰柱墩_可变b___装饰柱墩_可变b_1850_1050",
      "orgid": "559780",
      "isLeaf": true,
      "path": "House222,西区连廊（+1_5）,OST_GenericModel,装饰柱墩_可变b,装饰柱墩_可变b___装饰柱墩_可变b_1850_1050"
    }
  ],
  "success": true
}
```

#### 构件属性

```javascript
/**
* 获取叶子节点属性信息
* @param nodeId 叶子节点id
* @returns 节点属性信息
*/

await isehierarchyObj.GetNodeInfo(nodeId: string);

// 出参示例
{
  "result": [
    {
      "key": "Design Option",
      "value": "None",
      "type": "String"
    },
    {
      "key": "Type",
      "value": "萨伏伊别墅竖挺",
      "type": "String"
    },
    {
      "key": "Level",
      "value": "F3",
      "type": "String"
    }
  ],
  "success": true
}
```

#### 激活行为

```javascript
/**
* @param boolean true: 激活; false: 反激活
* 激活后: 构件聚焦、构件显隐、构件高亮等行为才会生效
*/

await isehierarchyObj.Active(true);
```

#### 构件点击行为

```javascript
/**
* @param 参数一: true: 点击构件高亮, false: 点击构件不高亮,
* @param 参数二: true: 点击构件隐藏, false: 点击构件不隐藏,
*/

await App.ise.ISEHierarchy.SetNodeClickEvent(true, false);
```

#### 构件点击响应

```javascript
/**
* @param {boolean} isOpen 开启获取点击构件的nodeId; 参数: true, false
* @param {boolean} highlight 点击构件是否高亮; 参数: true, false
*/

await App.ise.ISEHierarchy.SetNodeClickEnable(true, false);

// 接收示例:
await App.Renderer.UnRegisterSceneEvents(['OnComponentClicked']);
await App.Renderer.RegisterSceneEvents([
  {
    name: 'OnComponentClicked', func: ({ result }) => {
      console.log('nodeId::: ', result.nodeId, result)
    }
  }
])
```

#### 构件聚焦

```javascript
/**
 * @param nodeId 构件ID
 * @param highlight 是否高亮，默认 false 不高亮
 * @param cameraParams [选填] 构件聚焦
 */

const jsondata = {
  "rotation": {
    "pitch": -40, //俯仰角;取值范围[-90~0]
    "yaw": 0 //偏航角;取值范围[-180~180](0:东; 90:南; -90:北)
  },
  "distanceFactor": 0.5, //视野参数范围[0.1~1]; 占满屏幕百分比
  "flyTime": 1, //过渡时长(单位:秒)
}

await isehierarchyObj.SetNodeFocus(nodeId: string|number, highlight: boolean = false, jsondata );
```

#### 构件显隐

```javascript
await isehierarchyObj.SetNodeVisibility(nodeId: string | number | (string | number)[], visible: boolean = true);
```

#### 构件反选显隐

```javascript
await isehierarchyObj.SetOtherNodesVisibility(nodeId: string|number, visible: boolean = true);
```

#### 显示全部构件

```javascript
await isehierarchyObj.SetAllNodesVisibility();
```

#### 构件高亮

```javascript
/**
* @param nodeId 节点ID
* @param status 是否高亮, true：是 false：否
* @param unique 是否排它(唯一); status:true, colorStyle为空时候生效
* @param colorStyle [选填] 高亮颜色设置，仅本次有效
*    color: HEX颜色值
*    opacity: 透明度 默认0.5
*/
await isehierarchyObj.SetNodeHighLight(nodeId: string|number, status: boolean = true, unique: boolean = true, colorStyle?: { color: string; opacity?: number });
```

#### 清除构件高亮

```javascript
await App.ise.ISEHierarchy.ClearNodeHighLight();
```

### 材质替换（id: 712）

#### 获取材质

```javascript
/**
* 获取材质
* @param keyword [可选] 大小写敏感; 参数为空时, 获取所有材质;
*/

const res = await App.ise.GetMaterialList("Wood");
console.log(res);

/* keyword:
    Brick           // 砖石
    Concrete        // 混凝土
    Ground          // 地面
    Marble          // 大理石
    Metal           // 金属
    PaintSurface    // 漆面
    Floor           // 木地板
    Wood            // 木纹
*/

// 出参示例；
{
  "success": true,
  "message": "",
  "result": [
    {
      "cate": "Wood",
      "seedId": "55117649-435B-1430-77C2-EAA0E4ADD8B6",
      "index": "Wood_01",
      "name": "Wood_001"
    },
    {
      "cate": "Wood",
      "seedId": "C86239DC-4636-79A7-0814-D09E022B7109",
      "index": "Wood_02",
      "name": "Wood_002"
    }
  ]
}
```

[{"id":440,"name":"材质替换1","url":"/profile/upload/2025/11/28/材质替换1\_20251128144448A042.png","type":2,"raw":{"id":440,"fileName":"材质替换1.png","path":"/profile/upload/2025/11/28/材质替换1\_20251128144448A042.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2025-11-28T14:44:49","createdBy":"admin","updatedAt":"2025-11-28T14:44:49","updatedBy":"admin"}}]

[{"id":439,"name":"材质替换2","url":"/profile/upload/2025/11/28/材质替换2\_20251128144448A041.png","type":2,"raw":{"id":439,"fileName":"材质替换2.png","path":"/profile/upload/2025/11/28/材质替换2\_20251128144448A041.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2025-11-28T14:44:48","createdBy":"admin","updatedAt":"2025-11-28T14:44:48","updatedBy":"admin"}}]

#### 材质替换

```javascript
const jsondata = {
    seedId: "C86239DC-4636-79A7-0814-D09E022B7109",
    name: "Wood_002" // 材质名称[选填]
}

await App.ise.MaterialAction(jsondata);
```

#### 获取替换的材质

```javascript
/**
* @param boolean [可选] true: 扁平化返回材质对象; 默认: false
*/

const res = await cache.get('isehierarchy').GetMaterial(boolean);
console.log(res);

// 删除材质
res.result[0].result.object.Delete();
```

#### 高亮替换的材质

```javascript
// 获取替换的材
const res = await cache.get('isehierarchy').GetMaterial();

//材质高亮
const materialObj = result[0].result.object
await App.Scene.AddSelection([materialObj]);
await App.Scene.DrawSelection();


// 取消材质高亮
await App.Scene.RemoveSelection([materialObj]);
await App.Scene.DrawSelection();
```

## 工具

### 事件编辑器（id: 714）

#### 事件编辑器

本接口用于开启/关闭事件编辑器，开启后事件编辑器自带交互面板

```javascript
async function EventEditorAPI () {
  const jsondata = {
    "bPreviewModeInit": true //true; false
  }

  const res = await App.ise.EventEditor(jsondata);
  console.log('EventEditorAPI::: ', res)

}
```
