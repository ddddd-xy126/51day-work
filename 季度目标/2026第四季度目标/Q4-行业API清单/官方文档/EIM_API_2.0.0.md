# EIM API 2.0.0

> 来源：https://wdpapidoc.51aes.com/apifunc/wdpapi （typeId=7, versionId=101），抓取于 2026-10-27

## 通用事件监听

### 通用事件监听（id: 656）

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

#### 注册云渲染事件（可重复注册）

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

#### 注销重复已注册云渲染事件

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

## 安装部署

### 部署说明（id: 657）

#### 1.安装EimApi

```javascript
npm install wdpapi
npm install @wdp-api/eim-api
```

#### 2. 工程中引入EimApi

```javascript
import WdpApi from "wdpapi";
import EimApi from "@wdp-api/eim-api";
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

// 绑定EimApi功能到wdpapi对象
const res = await App.Plugin.Install(EimApi);
console.log(res.result.id)

// 插件卸载
await App.Plugin.Uninstall(res.result.id);
```

#### 4.获取版本信息

```javascript
const res = await App.ise.GetVersion();
console.log(res);

{
  "success": true,
  "message": "",
  "result": {
    "EimApiJsSdk": "1.0.0",
    "EimApiScenePlugins": "v1.0.0"
  }
}
```

## 通用行为

### 成员属性（id: 658）

#### 成员函数

```javascript
// 示例
const obj = new App.EIMTower({...});
obj.SetFocus(json);
obj.SetVisible(boolean);
obj.Get();
obj.Delete();
```

#### SetFocus(jsondata) 用途: 聚焦EIMTower实体

```javascript
const jsondata = {
  "rotation": {
    "pitch": -35, //俯仰角;取值范围[-90~0]
    "yaw": 0, //偏航角;取值范围[-180~180](0:东; 90:南; -90:北)
  },
  "distanceFactor": 0.8, //视野参数范围[0.1~1]; 占满屏幕百分比
  "flyTime": 1 //过渡时长(单位:秒)
}
```

#### SetVisible() 用途: 显隐EIMTower实体

```javascript
boolean() true:显示;false:隐藏
```

#### Get()

用途: 获取EIMTower信息

#### Delete()

用途:删除EIMTower实体

## 杆塔行为

### 创建杆塔（id: 659）

#### 结构模型 EIMTower

```javascript
new App.EIMTower({ ... })
```

#### 添加实体

```javascript
const entityObj = new App.EIMTower({
  "lineName": "线路名称", //线路名称
  "lineSBID": "线路业务ID", //线路ID
  "towerJsonDataArray": [
    {
      "seedId": "18a555dc23246e22d832884874d3aa84",//杆塔模型的seedId
      "towerId": "Tower1", //杆塔towerId
      "name": "示例杆塔1", //杆塔名称
      "lon": "121.46454356", //经度
      "lat": "31.22504466", //纬度
      "alt": "10", //坐标高度
      "yaw": 0, //旋转角度,0为正北,如果留空会自动计算
      "connectRules": [ //杆塔连接关系 是数组 可以连多个
        {
          "nextTowerId": "Tower2", //下一个杆塔的towerId
          "connectIndex": "(0,0),(1,1),(2,2),(3,3),(4,4),(5,5)",//点位连接关系
          "style": {
            "hang": 1, //导线弧垂
            "width": 2, //导线粗细
            "color": "ff2d97ff" //导线高亮时的颜色
          }
        }
      ]
    },
    {
      "seedId": "a07018540e3180bd393c47ef2b9fa0a9",
      "towerId": "Tower2",
      "name": "示例杆塔2",
      "lon": "121.48454356", //经度
      "lat": "31.24504466", //纬度
      "alt": "10", //坐标高度
      "yaw": 0,
      "connectRules": [
        {
          "nextTowerId": "Tower3",
          "connectIndex": "(0,0),(1,1),(2,2),(3,3),(4,4),(5,5)",
          "style": {
            "hang": 1,
            "width": 2,
            "color": "0fbbfeff"
          }
        }
      ]
    }
  ]
});

await App.Scene.Add(entityObj);
```

#### 导入数据并生成杆塔

```javascript
const data = "{\r\n\t\"Name\": \"线路名称\",\r\n\t\"SBID\": \"线路业务ID\",\r\n\t\"Data\": [\r\n\t\t{\r\n\t\t\t\"seedId\": \"18a555dc23246e22d832884874d3aa84\",\r\n\t\t\t\"towerId\": \"Tower1\",\r\n\t\t\t\"name\": \"示例杆塔1\",\r\n\t\t\t\"lon\": \"121.46468\",\r\n\t\t\t\"lat\": \"31.244084\",\r\n\t\t\t\"alt\": \"100.0\",\r\n\t\t\t\"yaw\": \"74.040301\",\r\n\t\t\t\"connectRules\": [\r\n\t\t\t\t{\r\n\t\t\t\t\t\"nextTowerId\": \"Tower2\",\r\n\t\t\t\t\t\"connectIndex\": \"(0,0),(1,1),(2,2),(3,3),(4,4),(5,5)\",\r\n\t\t\t\t\t\"style\":\r\n\t\t\t\t\t{\r\n\t\t\t\t\t\t\"hang\": 0.5,\r\n\t\t\t\t\t\t\"width\": 2,\r\n\t\t\t\t\t\t\"color\": \"F694FFFF\"\r\n\t\t\t\t\t}\r\n\t\t\t\t}\r\n\t\t\t]\r\n\t\t},\r\n\t\t{\r\n\t\t\t\"seedId\": \"a07018540e3180bd393c47ef2b9fa0a9\",\r\n\t\t\t\"towerId\": \"Tower2\",\r\n\t\t\t\"name\": \"示例杆塔2\",\r\n\t\t\t\"lon\": \"121.487627\",\r\n\t\t\t\"lat\": \"31.249695\",\r\n\t\t\t\"alt\": \"100.0\",\r\n\t\t\t\"yaw\": \"90.0\",\r\n\t\t\t\"connectRules\": [\r\n\t\t\t\t{\r\n\t\t\t\t\t\"nextTowerId\": \"Tower3\",\r\n\t\t\t\t\t\"connectIndex\": \"(0,0),(1,1),(2,2),(3,3),(4,4),(5,5)\",\r\n\t\t\t\t\t\"style\":\r\n\t\t\t\t\t{\r\n\t\t\t\t\t\t\"hang\": 0.5,\r\n\t\t\t\t\t\t\"width\": 2,\r\n\t\t\t\t\t\t\"color\": \"FE11C2FF\"\r\n\t\t\t\t\t}\r\n\t\t\t\t}\r\n\t\t\t]\r\n\t\t}\r\n\t]\r\n}"

const res = await cache.get('eimtower').ImportData(data );
```

#### 重建杆塔

```javascript
const jsondata = {
  "lineName": "线路名称", //线路名称
  "lineSBID": "线路业务ID", //线路ID
  "towerJsonDataArray": [
    {
      "seedId": "18a555dc23246e22d832884874d3aa84",//杆塔模型的seedId
      "towerId": "Tower1", //杆塔towerId
      "name": "示例杆塔1", //杆塔名称
      "lon": "121.48454356", //经度
      "lat": "31.24504466", //纬度
      "alt": "10", //坐标高度
      "yaw": 0, //旋转角度,0为正北,如果留空会自动计算
      "connectRules": [ //杆塔连接关系 是数组 可以连多个
        {
          "nextTowerId": "Tower2", //下一个杆塔的towerId
          "connectIndex": "(0,0),(1,1),(2,2),(3,3),(4,4),(5,5)",//点位连接关系
          "style": {
            "hang": 1, //导线弧垂
            "width": 2, //导线粗细
            "color": "ff27c6ff" //导线高亮时的颜色
          }
        }
      ]
    },
    {
      "seedId": "a07018540e3180bd393c47ef2b9fa0a9",
      "towerId": "Tower2",
      "name": "示例杆塔2",
      "lon": "121.48454356",
      "lat": "31.24504466",
      "alt": "10",
      "yaw": 0,
      "connectRules": [
        {
          "nextTowerId": "Tower3",
          "connectIndex": "(0,0),(1,1),(2,2),(3,3),(4,4),(5,5)",
          "style": {
            "hang": 1,
            "width": 2,
            "color": "d8eaffff"
          }
        }
      ]
    }
  ]
}

const res = await cache.get('eimtower').RebuildAllTowers(jsondata);
```

#### 导入数据创建新杆塔

```javascript
const data = {
  "entityName": "线路_entityName2",
  "jsonString": "{\r\n\t\"Name\": \"线路名称\",\r\n\t\"SBID\": \"线路业务ID\",\r\n\t\"Data\": [\r\n\t\t{\r\n\t\t\t\"seedId\": \"18a555dc23246e22d832884874d3aa84\",\r\n\t\t\t\"towerId\": \"Tower1\",\r\n\t\t\t\"name\": \"示例杆塔1\",\r\n\t\t\t\"lon\": \"121.46468\",\r\n\t\t\t\"lat\": \"31.244084\",\r\n\t\t\t\"alt\": \"100.0\",\r\n\t\t\t\"yaw\": \"74.040301\",\r\n\t\t\t\"connectRules\": [\r\n\t\t\t\t{\r\n\t\t\t\t\t\"nextTowerId\": \"Tower2\",\r\n\t\t\t\t\t\"connectIndex\": \"(0,0),(1,1),(2,2),(3,3),(4,4),(5,5)\",\r\n\t\t\t\t\t\"style\":\r\n\t\t\t\t\t{\r\n\t\t\t\t\t\t\"hang\": 0.5,\r\n\t\t\t\t\t\t\"width\": 2,\r\n\t\t\t\t\t\t\"color\": \"F694FFFF\"\r\n\t\t\t\t\t}\r\n\t\t\t\t}\r\n\t\t\t]\r\n\t\t},\r\n\t\t{\r\n\t\t\t\"seedId\": \"a07018540e3180bd393c47ef2b9fa0a9\",\r\n\t\t\t\"towerId\": \"Tower2\",\r\n\t\t\t\"name\": \"示例杆塔2\",\r\n\t\t\t\"lon\": \"121.487627\",\r\n\t\t\t\"lat\": \"31.249695\",\r\n\t\t\t\"alt\": \"100.0\",\r\n\t\t\t\"yaw\": \"90.0\",\r\n\t\t\t\"connectRules\": [\r\n\t\t\t\t{\r\n\t\t\t\t\t\"nextTowerId\": \"Tower3\",\r\n\t\t\t\t\t\"connectIndex\": \"(0,0),(1,1),(2,2),(3,3),(4,4),(5,5)\",\r\n\t\t\t\t\t\"style\":\r\n\t\t\t\t\t{\r\n\t\t\t\t\t\t\"hang\": 0.5,\r\n\t\t\t\t\t\t\"width\": 2,\r\n\t\t\t\t\t\t\"color\": \"FE11C2FF\"\r\n\t\t\t\t\t}\r\n\t\t\t\t}\r\n\t\t\t]\r\n\t\t}\r\n\t]\r\n}"
}

const { result } = await App.eim.CreateByImportData(data);
```

#### 批量摆放杆塔

```javascript

const jsondata = {
  "seedId": "a07018540e3180bd393c47ef2b9fa0a9",
  "lineName": "线路名称",
  "lineSBID": "线路业务ID",
  "towerId": "Tower2",
  "towerName": "示例杆塔33",
  "nameStartNum": 1,
  "connectPoints": "(0,0),(1,1),(2,2),(3,3),(4,4),(5,5)",
  "style": {
    "hang": 0.5,
    "width": 2,
    "color": "6afea1ff"
  },
  "snapMode": "Surface", //Ground: 地面; Surface: 表面
  "bBatchMode": true , //是否为批量创建(要手动执行EndAction才会刷出Entity)
  "bAppendMode": false, //是否为追加模式 即将 {数据} 加入到已有的Entity里, 如果为true必须填下面的eid
  "eid": "-9151314296309711292" //追加模式时数据要加入到的杆塔entity的eid
}

const res = await App.eim.EIMTowerAction(jsondata);

cache.set('eimtower3', res.result.object);

// 线路高亮
cache.get('eimtower3').ToggleTowerLineHighLight({ "bIsHighLight": true });


// 结束摆放
await App.eim.EIMTowerEndAction({
  "bIsCancel": false //true: 取消操作; false: 结束摆放
});
```

#### 批量创建一批杆塔

```javascript
const jsondata = {
  "locations": [
    [121.47384276,31.23171597,50],
    [121.48763296,31.23575888,50],
    [121.47854937,31.22941733,50]
  ],
  "seedId": "a07018540e3180bd393c47ef2b9fa0a9", //杆塔模型的seedId
  "connectPoints": "(0,0),(1,1),(2,2),(3,3),(4,4),(5,5)", //连线规则字符串
  "style": {
    "hang": 1, //弧垂
    "width": 2, //粗细
    "color": "8289ffff" //高亮颜色
  },
  "towerName": "Tower" //杆塔名称前缀
}

const res = await App.eim.GenerateMultiTowerData(jsondata);
```

#### 新增一根杆塔

```javascript
const jsondata = {
  "seedId": "a07018540e3180bd393c47ef2b9fa0a9",//杆塔模型的seedId
  "towerId": "Tower3", //杆塔towerId
  "name": "示例杆塔1", //杆塔名称
  "lon": "121.48454356", //经度
  "lat": "31.24504466", //纬度
  "alt": "10", //坐标高度
  "yaw": "", //旋转角度,0为正北,如果留空会自动计算
  "connectRules": [ //杆塔连接关系 是数组 可以连多个
    {
      "nextTowerId": "Tower4", //下一个杆塔的towerId
      "connectIndex": "(0,0),(1,1),(2,2),(3,3),(4,4),(5,5)",//点位连接关系
      "style": {
        "hang": 1, //导线弧垂
        "width": 2, //导线粗细
        "color": "ffd640ff" //导线高亮时的颜色
      }
    }
  ]
}

const res = await cache.get('eimtower').AddSingleTower(jsondata);
```

#### 批量新增一批杆塔

```javascript
const jsondata = [
  {
    "seedId": "18a555dc23246e22d832884874d3aa84", //杆塔模型的seedId
    "towerId": "Tower11", //杆塔towerId
    "name": "示例杆塔11", //杆塔名称
    "lon": "121.47561436", //经度
    "lat": "31.22849692", //纬度
    "alt": "50", //海拔 [选填]
    "yaw": "", //旋转角度,0为正北,如果留空会自动计算
    "connectRules": [ //杆塔连接关系 是数组 可以连多个
      {
        "nextTowerId": "Tower22", //下一个杆塔的towerId
        "connectIndex": "(0,0),(1,1),(2,2),(3,3),(4,4),(5,5)", //点位连接关系
        "style": {
          "hang": 1, //导线弧垂
          "width": 2, //导线粗细
          "color": "88b6ffff" //导线高亮时的颜色
        }
      }
    ]
  },
  {
    "seedId": "a07018540e3180bd393c47ef2b9fa0a9",
    "towerId": "Tower22",
    "name": "示例杆塔22",
    "lon": "121.47586796", //经度
    "lat": "31.23678271", //纬度
    "alt": "50", //海拔 [选填]
    "yaw": "",
    "connectRules": [
      {
        "nextTowerId": "Tower33",
        "connectIndex": "(0,0),(1,1),(2,2),(3,3),(4,4),(5,5)",
        "style": {
          "hang": 1,
          "width": 2,
          "color": "fe0f5aff"
        }
      }
    ]
  }
]

const res = await cache.get('eimtower').BatchAddTowers(jsondata);
```

#### 聚焦到一根杆塔

```javascript
const jsondata = {
  "towerId": "Tower1", //杆塔towerId
  "targetPosition": [], //[选填] 目标坐标
  "rotation": {
    "pitch": -40, //俯仰角;取值范围[-90~0]
    "yaw": 0, //偏航角;取值范围[-180~180](0:东; 90:南; -90:北)
  },
  "distance": 50, //距离(单位:米)
  "flyTime": 1 //过渡时长(单位:秒)
}

const res = await cache.get('eimtower').SingleTowerFocus(jsondata);
```

### 更新杆塔（id: 660）

#### 批量更新一部分杆塔的数据

```javascript
const jsondata = [
  { //杆塔数据; 下面参数皆可选
    "seedId": "18a555dc23246e22d832884874d3aa84",//杆塔模型的seedId
    "towerId": "Tower1", //杆塔towerId
    "name": "示例杆塔1", //杆塔名称
    "lon": "121.48454356", //经度
    "lat": "31.24504466", //纬度
    "alt": "10", //坐标高度
    "yaw": 0, //旋转角度,0为正北,如果留空会自动计算
    "connectRules": [ //杆塔连接关系 是数组 可以连多个
      {
        "nextTowerId": "Tower2", //下一个杆塔的towerId
        "connectIndex": "(0,0),(1,1),(2,2),(3,3),(4,4),(5,5)",//点位连接关系
        "style": {
          "hang": 1, //导线弧垂
          "width": 2, //导线粗细
          "color": "40ffa3ff" //导线高亮时的颜色
        }
      }
    ]
  },
  {
    "seedId": "a07018540e3180bd393c47ef2b9fa0a9",
    "towerId": "Tower2",
    "name": "示例杆塔2",
    "lon": "121.46454356", //经度
    "lat": "31.23504466", //纬度
    "alt": "10", //坐标高度
    "yaw": 0,
    "connectRules": [
      {
        "nextTowerId": "Tower3",
        "connectIndex": "(0,0),(1,1),(2,2),(3,3),(4,4),(5,5)",
        "style": {
          "hang": 1,
          "width": 2,
          "color": "3ac1ffff"
        }
      }
    ]
  }
]

const res = await cache.get('eimtower').BatchUpdateTowers(jsondata);
```

#### 更新一根塔的位置

```javascript
const jsondata = {
"towerId": "Tower1", //要更新的杆塔towerId
"location": [121.46536223,31.22588322, 30],
"bAutoUpdateRotation": false, //是否自动更新杆塔的旋转(自动计算)
"bUpdateOtherTowerRotation": false, //是否更新和这跟塔相连的其他塔的旋转
}

const res = await cache.get('eimtower').UpdateSingleTowerLocation(jsondata);
```

#### 更新一根杆塔的角度

```javascript
const jsondata = {
"towerId": "Tower2", //要更新的杆塔towerId
"rotationYaw": 30, //角度; 如果为空,自动设置角度
}

const res = await cache.get('eimtower').UpdateTowerRotation(jsondata);
```

#### 自动更新杆塔的角度

```javascript
const res = await cache.get('eimtower').UpdateAllTowerAutoRotation();
```

#### 替换一根杆塔的模型

```javascript
const jsondata = {
"towerId": "Tower2", //要替换模型的杆塔towerId
"newMeshId": "b1fd0176ff8a30ae05d8b6ff0c285278", //要替换的新模型seedId
}

const res = await cache.get('eimtower').ReplaceSingleTowerMesh(jsondata);
```

#### 更新一根塔的数据

```javascript
const jsondata = {
"towerId": "Tower2", //当前的杆塔towerId,如果要修改towerId,在这里填旧towerId,在下面的数据里填新towerId
"towerJsonData": { //杆塔数据; 下面参数皆可选
  "seedId": "a07018540e3180bd393c47ef2b9fa0a9", //杆塔模型的seedId
  "towerId": "", //杆塔towerId
  "name": "示例杆塔2", //杆塔名称
  "lon": "121.48454356", //经度
  "lat": "31.24504466", //纬度
  "alt": "10", //坐标高度
  "yaw": "", //旋转角度,0为正北,如果留空会自动计算
  "connectRules": [ //杆塔连接关系 是数组 可以连多个
    {
      "nextTowerId": "Tower3", //下一个杆塔的towerId
      "connectIndex": "(0,0),(1,1),(2,2),(3,3),(4,4),(5,5)",//点位连接关系
      "style": {
        "hang": 1, //导线弧垂
        "width": 2, //导线粗细
        "color": "4b20ffff" //导线高亮时的颜色
      }
    }
  ]
}
}

const res = await cache.get('eimtower').UpdateSingleTowerData(jsondata);
```

### 获取数据（id: 661）

#### 获取模型列表

```javascript
/**
* 查询daas服务中上传的模型
* @param keyword [可选] 搜索关键词, 模糊搜索, 大小写敏感
* @param pager 分页配置 [可选] pageSize: 分页大小(默认: 20), pageNumber: 当前页面
*/

const res = await App.eim.GetModelList('电塔', { pageSize: 2, pageNumber: 1 });

// 出参示例：
{
  "result": {
    "data": [
      {
        "assetId": "bf7323e6f9fbf24dcf6aea42e3251056",
        "assetName": "电塔01",
        "ext": "fbx",
        "seedId": "02203e7888ed5c0e4b3dd748fb48fd5e",
        "size": 49507665,
        "type": "model",
        "version": "0.0.1"
      },
      {
        "assetId": "ac10d4d8ff61b91c16fd0c7edb35037b",
        "assetName": "电塔02",
        "ext": "fbx",
        "seedId": "02203e7888ed5c0e4b3dd748fb48fd5e",
        "size": 49507634,
        "type": "model",
        "version": "0.0.1"
      }
    ],
    "total": 35,
    "totalPage": 7,
    "pageNumber": 1
  },
  "success": true
}
```

#### 导出当前杆塔数据

```javascript
/**
  * @param { boolean } true: 以json格式导出数据; false:以文本格式导出数据
*/

const res = await cache.get('eimtower').ExportData(true);
```

#### 获取一根杆塔数据

```javascript
const jsondata = {
  "towerId": "Tower2"
}

const res = await cache.get('eimtower').GetSingleTowerData(jsondata);
```

#### 获取一根杆塔尺寸数据

```javascript
const jsondata = {
  "towerId": "Tower2"
}

const res = await cache.get('eimtower').GetSingleTowerSizeData(jsondata);
```

#### 获取多个杆塔数据

```javascript
const jsondata = {
  "towerIds": ["Tower1", "Tower2"] //要查找的towerId
}

const res = await cache.get('eimtower').GetMultiTowerData(jsondata);
```

#### 获取一根杆塔的角度

```javascript
const jsondata = {
"towerId": "Tower2" //要查找的杆塔towerId
}

const res = await cache.get('eimtower').GetTowerRotation(jsondata);
```

#### 获取杆塔数据

```javascript
const res = await cache.get('eimtower').GetTowerData();
```

#### 获取全部杆塔数据

```javascript
const jsondata = [
  cache.get('eimtower'),
]

const res = await App.eim.GetAllTowerData(jsondata);
```

### 高亮行为（id: 662）

#### 线路高亮

```javascript
const jsondata = {
  "bIsHighLight": true //true, false
}

const res = await cache.get('eimtower').ToggleTowerLineHighLight(jsondata);
```

#### 多条线路高亮

```javascript
const jsondata = {
  "objs": [cache.get('eimtower')],
  "bIsHighLight": true //true, false
}

const res = await App.eim.ToggleMultiTowerLineHighLight(jsondata);
```

#### 获取线路高亮状态

```javascript
const res = await cache.get('eimtower').GetIsTowerLineHighLight();
```

#### 设置杆塔高亮

```javascript
const jsondata = {
  "towerId": "Tower1", //要高亮的杆塔towerId
  "bShowHighLight": true //true, false
}

const res = await cache.get('eimtower').ToggleTowerHighLight(jsondata);
```

#### 获取杆塔高亮状态

```javascript
const res = await cache.get('eimtower').GetIsTowerHighLight();
```

#### 获取杆塔高亮信息

```javascript
const res = await cache.get('eimtower').GetHighLightTower();
```

### 删除与事件（id: 663）

#### 删除一根杆塔

```javascript
const jsondata = {
  "towerId": "Tower2"
 }

 const res = await cache.get('eimtower').RemoveSingleTower(jsondata);
```

#### 删除多根杆塔

```javascript
const jsondata = [
 "Tower11", "Tower22"
]

const res = await cache.get('eimtower').RemoveSingleTowers(jsondata);
```

#### 杆塔鼠标事件和回调

```javascript
const jsondata = {
  "bActiveEvent": true, //是否开启工具
  "bShowHoverHighLight": true, //是否在鼠标Hover时高亮杆塔
  "bShowSocketIndex": false //是否显示杆塔的SocketUI
}

const res = await App.eim.SetTowerMouseEvent(jsondata);



// 事件注册回调
await App.Renderer.UnRegisterSceneEvents(['OnTowerHoverBeginEvent', 'OnTowerHoverEndEvent', 'OnTowerClickEvent']);

await App.Renderer.RegisterSceneEvents([
  {
    name: 'OnTowerHoverBeginEvent', func: function (res) {
      console.log('[HoverBegin 鼠标滑入]', JSON.stringify(res,null,2))
    }
  },
  {
    name: 'OnTowerHoverEndEvent', func: function (res) {
      console.log('[HoverEnd 鼠标滑出]', JSON.stringify(res,null,2))
    }
  },
  {
    name: 'OnTowerClickEvent', func: function (res) {
      console.log('[Click 鼠标点击]', JSON.stringify(res,null,2))
    }
  }
])
```

#### 杆塔鼠标点击事件

```javascript
cache.get('eimtower').onTowerClick(({ result }) => {

  const { towerId, object } = result;

  console.log('[Mouse Click]', towerId);
  console.log('[Mouse Click]', object);

});
```
