# AESRT API 2.1.0

> 来源：https://wdpapidoc.51aes.com/apifunc/wdpapi （typeId=9, versionId=103），抓取于 2026-10-27

## 通用事件监听

### 通用事件监听（id: 718）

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

#### 注销场景事件

```javascript
await App.Renderer.UnRegisterSceneEvent(['OnWdpSceneIsReady']);
```

#### 场景事件注册（可重复注册）

```javascript
await App.Renderer.RegisterSceneEvents([
    {
        name: 'OnEntityClicked', func: async function (res) {
            console.log(res)
        }
    }
])
```

#### 获取已注册重复注册事件

```javascript
const res = await App.Renderer.GetRegisterSceneEvents();
console.log(res);
```

#### 注销已注册重复注册事件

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

## 插件介绍

### 插件介绍（id: 719）

#### AES-RT API

• AES-RT API是基于AES-RT封装的API接口，目标是开放AES-RT的能力，充分利用TWE的性能与扩展潜力，在AES6底板之上提供强大的GIS二次开发能力。

• 与TWE深度融合，实现了地形高程的动态变化，地形贴图的外源加载和动态切换；

• 强大的GIS能力，AES-RT在覆盖原GISAPI基础上，实现了功能的进一步拓展和深化；

• 海量的数据支持，全面兼容OGC服务，各类栅格数据，矢量数据全面支持；

• 丰富的二次开放接口，实现了图层-要素级别等的精细化控制。

### 版本历史（id: 720）

#### WdpApi 版本历史

版本: 1.0.0发布日期: 2025.09.1

• 发布WMS, WMTS, WFS, WCS, SHP, GEOJSON, TIFF等文件加载功能

• 发布图层平移、旋转、删除、聚焦等图层操作功能

• 发布矢量要素聚焦、隐藏、高亮等矢量要素功能

## 安装部署

### 部署说明（id: 722）

#### 1.安装aesrt-api

```javascript
npm install wdpapi
npm install @wdp-api/aesrt-api
```

#### 2. 工程中引入aesrt-api

```javascript
import WdpApi from "wdpapi";
import AesRTApi from "@wdp-api/aesrt-api";
```

#### 3. 初始化插件

```javascript
// 设置初始化参数
const config = {
  id: 'player', // [必填] 渲染场景容器(DOM id)
  url: 'http://IP:Port/service', // [必填] 云渲染服务地址,通过云平台获取
  order: '8099702a64dbb8ef4a0a2f7b5b1c42b0', // [必填] 云渲染口令, 通过云平台获取
  resolution: [3840, 2160], //[选填] 设置云渲染输出分辨率[宽度，高度]
  debugMode: 'normal', //[选填] none: 无日志输出, normal: 普通级别日志输出，high：高级别日志输出，all：全日志输出
  keyboard: { //[选填] 键盘事件（开关）
    normal: false, //[选填] 键盘事件, 不包含 F1~F12 [默认禁用]
    func: false //[选填] 键盘 F1 ~ F12 按键 [默认禁用]
  },
  prefix: '', // [选填] 二次代理时填写的云平台路径名（/service）
  initLog: false, // [选填]  true = 显示品牌logo日志， false=不显示品牌logo日志
  bCached: false, // [选填]  true = 场景加载完。默认缓存场景中所有对象， false = 场景加载完。不缓存场景中所有对象
}

// 实例化wdpapi对象
const App = new WdpApi(config);

// 绑定AesRTApi功能到wdpapi对象
const res = await App.Plugin.Install(AesRTApi);
console.log(res.result.id)

// 插件卸载
await App.Plugin.Uninstall(res.result.id);
```

#### 4. 初始化插件

```javascript
const res = await App.aesrt.init();
console.log(res)
```

### 初始化（id: 723）

#### 初始化AesRT Api（调用AesRT Api 功能前必须先初始化）

```javascript
const res = await App.aesrt.Init();

console.log(res);
```

#### 获取AesRT Api版本

```javascript
const res = await App.aesrt.GetVersion();

console.log(res);
```

#### 切换坐标系

```javascript
const coordType = "MERCATOR";
// MERCATOR: 墨卡托投影,
// ORTHO: 正射投影

const res = await App.aesrt.UpdateProjection(coordType);

console.log(res);
```

## （高级版）通用行为

### 成员属性（id: 724）

#### 获取AesRT Api版本

```javascript
const res = await App.aesrt.GetVersion();
console.log(res);
```

#### 聚焦图层

对所有类型的AESRT 图层生效

```javascript
// 获取创建时缓存的对象
const object = cache.get('layer');

const res = await object.SetLayerFocus({
  "rotation": {
    "pitch": -10, //俯仰角;取值范围[-90~0]
    "yaw": 0, //偏航角;取值范围[-180~180](0:东; 90:南; -90:北)
    "roll": 0 //翻滚角;取值范围[-180~180]
  },
  "distanceFactor": 0.2, //视野参数范围[0.1~1]; 占满屏幕百分比
  "flyTime": 1 //过渡时长(单位:秒)
});

console.log(res);
```

#### 显示/隐藏图层

显示隐藏图层, 对所有类型的AESRT 图层生效

```javascript
// 获取创建时缓存的对象
const obj = cache.get('layer');
obj.SetLayerVisible(true);  //true 显示  ;false 隐藏
```

#### 偏移图层

偏移图层位置, 对所有类型的AESRT 图层生效

```javascript
// 获取创建时缓存的对象
const obj = cache.get('layer');
//创建图层后偏移图层
obj.SetOffset({
     "offset":[100,100,10]  //x,y,z单位cm
});
```

#### 旋转图层

旋转图层, 对所有类型的AESRT 图层生效

```javascript
// 获取创建时缓存的对象
const obj = cache.get('layer');
const res = await object.SetLayerRotation({
  "rotation": {
    "pitch": 0, //俯仰角;取值范围[-180~180]
    "yaw": 30, //偏航角;取值范围[-180~180]
    "roll": 0 //翻滚角;取值范围[-180~180]
  }
})

console.log(res);
```

#### 获取图层属性

对所有类型的AESRT 图层生效

```javascript
// 获取创建时缓存的对象
const object = cache.get('wms');
const res = await object.GetData();
console.log(res);
```

#### 获取图层信息

获取图层属性,对所有类型的AESRT 图层生效

```javascript
// 获取创建时缓存的对象
const obj = cache.get('layer');
// 创建图层后获取图层信息
const info=obj.GetLayerInfo();
console.log(info)
```

返回:

```javascript
{
    "success": true,
    "message": "",
    "result": {
        "driver": "GeoJson",
        "url": "file:///D:/IBG/RTData/GeoJSONs/hainan4.geojson",
        "geometryType": "POLYGON",
        "layerType": "VECTOR",
        "projection": "GEODETIC"
    }
}
```

#### 图层点击事件

开启图层点击事件监听,所有图层有效,

```javascript
// 对全部类型开启点击事件
App.aesrt.SetLayerClick("Layer", (res) => {
  console.log(res);
});

// 对单个图层开启点击事件
const object = cache.get('vector');
const res = await object.SetLayerClick('Layer');
console.log(res)

// 事件监听
object.OnClickEvent(ev => {
  console.log(ev);
});

// Feature 元素可点击
// Layer 图层可点击
// None 任何元素不可点击
```

返回:

```javascript
{
  "success": true,
  "message": "",
  "result": {
    "eid": "-9151314264437434202",
    "layerInfo": {
      "driver": "GeoJson",
      "url": "file:///D:/IBG/RTData/GeoJSONs/hainan4.geojson",
      "geometryType": "POLYGON",
      "layerType": "VECTOR",
      "projection": "GEODETIC",
      "sceneChangeInfo": {
        "addedEids": [],
        "removedEids": [],
        "updateInfo": {}
      }
    },
    "bSuccess": true
  },
  "type": "Layer"
}
```

#### 要素点击事件

开启要素点击事件监听,所有矢量图层/WFS图层有效

```javascript
// 对全部类型开启点击事件
App.aesrt.SetLayerClick("Feature", (res) => {
  console.log(res);
});

// 对单个图层开启点击事件
const object = cache.get('vector');
const res = await object.SetLayerClick('Feature');
console.log(res)

// 事件监听
object.OnClickEvent(ev => {
  console.log(ev);
});

// Feature 元素可点击
// Layer 图层可点击
// None 任何元素不可点击
```

返回:

```javascript
{
  "success": true,
  "message": "",
  "result": {
    "fId": "77",
    "selectionProperty": {
      "properties": {
        "省代码": "460000",
        "省": "海南省",
        "市代码": "469028",
        "市": "陵水黎族自治县",
        "类型": "省直辖县",
        "gdp": "62"
      }
    },
    "bSuccess": true
  }
```

#### 删除图层

对所有类型的AESRT 图层生效

```javascript
// 获取创建时缓存的对象
const object = cache.get('layer');
await object.Delete();
```

#### 删除所有图层

对所有类型的AESRT 图层生效

```javascript
const res = await App.aesrt.RemoveAll();
```

## （高级版）矢量数据

### 加载SHP&GEOJSON文件（id: 725）

#### 添加点数据

本接口用于添加SHP/geojson点数据

```javascript
const entityObj = new App.Vector({
  "url": "http://200.10.99.220:8080/hainan4.geojson", //支持本地绝对路径,本地相对路径,网络地址
  "zType": "z", //z: 文件中的z值+z; z+m:文件中的z值+m值+z; none:不使用文件中的高度,只用z;
  "z": 1500,  //高度偏移，单位：m
  "geometryType": "point", //polygon, line, point
  "point": {
    "random": false,  //是否设置随机颜色
    "symbolField": "GDP", //样式配置属性,置空时所有要素使用polygonFeatures中的第一组样式
    "symbolScheme": "NumRange", //EqualStr, ContainStr, EqualNum, NumRange
    "pointFeatures": [
      {
        "symbolParams": "0,200",
        "featureStyle": {
          "PixelSize": true, //是否以像素为单位定义点大小，true时pointSize为像素，false时pointSize为米
          "pointColor": "00f1d0eb", //点颜色
          "pointSize": 100, //点大小
          "pointStyle": "Circle", //点的样式
          "Text": ["GDP", "ff0000ff", "30"] //文本内容关联到矢量数据的属性，输入的是属性的key
        }
      },
      {
        "symbolParams": "200,400",
        "featureStyle": {
          "PixelSize": true, //是否以像素为单位定义点大小，true时pointSize为像素，false时pointSize为米
          "pointColor": "fff1d0eb", //点颜色
          "pointSize": 100, //点大小
          "pointStyle": "Circle", //点的样式
          "Text": ["GDP", "ff0000ff", "30"] //文本内容关联到矢量数据的属性，输入的是属性的key
        }
      }
    ]
  }
});

// tip::: 向场景中添加实体
const res = await App.Scene.Add(entityObj);
```

#### 参数解释

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数名** | **类型** | **必填** | **含义** | **备注** |
| url | string | 是 | 数据文件地址 | 支持http地址和本地绝对路径两种模式：  [http://http://200.10.99.220:8080/hainan4.geojson](http://http//200.10.99.220:8080/hainan4.geojson)  file:///D:/Data/hainan4.geojson |
| ztype | string | 是 | 高度取值方式 | z: 文件中的z值+z; z+m:文件中的z值+m值+z; none:不使用文件中的高度,只用z; |
| z | string | 是 | 默认的高度偏移 | 单位：m |
| geometryType | string | 是 | 矢量要素类型 | 枚举值包含：polygen 多边形；ponit 点；line 线 |
| point | object | 是 | 点样式设置 |  |
| point.random | bool | 是 | 是否使用随机颜色 | true：所有要素使用随机颜色；false：所有要素使用指定的颜色 |
| point.symbolField | string | 是 | 样式匹配所选择的要素属性 | 矢量数据中的属性字段key，可置空，置空时默认选择polygonFeatures中定义的第一组样式 |
| point.symbolScheme | string | 是 | 属性匹配方式 | EqualStr：字符串精确匹配, ContainStr字符串关键字匹配, EqualNum 数值精确匹配, NumRange数值范围匹配 |
| point.pointFeatures | array | 是 | 点样式列表 |  |
| point.pointFeatures.symbolParams | string | 是 | 此样式所匹配的值 | 当为数字范围时“100,200”，代表值在100-200之间的要素使用此样式 |
| point.pointFeatures.featureStyle | object | 是 | 点样式 |  |
| point.pointFeatures.featureStyle.PixelSize | bool | 是 | 是否采用像素单位 | 是否以像素为单位定义点大小，true时pointSize为像素，false时pointSize为米 |
| point.pointFeatures.featureStyle.pointColor | string | 是 | 点颜色 | HEXA颜色 |
| point.pointFeatures.featureStyle.pointSize | string | 是 | 点的尺寸 |  |
| point.pointFeatures.featureStyle.pointStyle | string | 是 | 点的外观样式 | 可选：Circle |
| point.pointFeatures.featureStyle.Text | array | 是 | 点上文字信息 | ["GDP, "ff0000ff", "30"] 三个元素分别代表文本内容关联到矢量数据的属性key，文字颜色以及文字大小 |

#### 添加线数据

本接口用于添加SHP/geojson线数据

```javascript
const entityObj = new App.Vector({
  "url": "http://200.10.99.220:8080/hainan4.geojson", //支持本地绝对路径,本地相对路径,网络地址
  "zType": "z", //z: 文件中的z值+z; z+m:文件中的z值+m值+z; none:不使用文件中的高度,只用z;
  "z": 1500,  //高度偏移
  "geometryType": "line", //polygon, line, point
  "line": {
    "random": false,  //是否设置随机颜色
    "symbolField": "GDP", //样式配置属性,置空时所有要素使用geoFeatureSymbolArray中的第一组样式
    "symbolScheme": "NumRange", //EqualStr, ContainStr, EqualNum, NumRange
    "lineFeatures": [
      {
        "symbolParams": "1", //属性值或者属性范围
        "geoFeatureStyle": { //该属性值或者属性条件下的多边形样式
          "PixelSize": true, //是否以像素为单位定义点大小，true时pointSize为像素，false时pointSize为米
          "lineColor": "00f1d0eb", //线颜色
          "lineWidth": 3, //线宽
          "lineStyle": "Plane" //样式
        }
      },
      {
        "symbolParams": "2",
        "geoFeatureStyle": {
          "PixelSize": true, //是否以像素为单位定义点大小，true时pointSize为像素，false时pointSize为米
          "lineColor": "00f1d0eb", //线颜色
          "lineWidth": 10, //线宽
          "lineStyle": "Plane" //样式
        }
      }
    ]
  }
});

// tip::: 向场景中添加实体
const res = await App.Scene.Add(entityObj);
```

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数名** | **类型** | **必填** | **含义** | **备注** |
| url | string | 是 | 数据文件地址 | 支持http地址和本地绝对路径两种模式：  [http://http://200.10.99.220:8080/hainan4.geojson](http://http//200.10.99.220:8080/hainan4.geojson)  file:///D:/Data/hainan4.geojson |
| ztype | string | 是 | 高度取值方式 | z: 文件中的z值+z; z+m:文件中的z值+m值+z; none:不使用文件中的高度,只用z; |
| z | string | 是 | 默认的高度偏移 | 单位：m |
| geometryType | string | 是 | 矢量要素类型 | 枚举值包含：polygen 多边形；ponit 点；line 线 |
| line | object | 是 | 线样式设置 |  |
| line.random | bool | 是 | 是否使用随机颜色 | true：所有要素使用随机颜色；false：所有要素使用指定的颜色 |
| line.symbolField | string | 是 | 样式匹配所选择的要素属性 | 矢量数据中的属性字段key，可置空，置空时默认选择polygonFeatures中定义的第一组样式 |
| line.symbolScheme | string | 是 | 属性匹配方式 | EqualStr：字符串精确匹配, ContainStr字符串关键字匹配, EqualNum 数值精确匹配, NumRange数值范围匹配 |
| line.lineFeatures | array | 是 | 线样式列表 |  |
| line.lineFeatures.symbolParams | string | 是 | 此样式所匹配的值 | 当为数字范围时“100,200”，代表值在100-200之间的要素使用此样式 |
| line.lineFeatures.geoFeatureStyle | object | 是 | 线样式 |  |
| line.lineFeatures.geoFeatureStyle.PixelSize | bool | 是 | 是否采用像素单位 | 是否以像素为单位定义线的宽度，true时pointSize为像素，false时pointSize为米 |
| line.lineFeatures.geoFeatureStyle.lineColor | string | 是 | 线颜色 | HEXA颜色 |
| line.lineFeatures.geoFeatureStyle.lineWidth | string | 是 | 线的宽度 |  |
| line.lineFeatures.geoFeatureStyle.lineStyle | string | 是 | 线的外观样式 | 可选：Plane |

#### 添加面数据

本接口用于添加SHP/geojson面数据

```javascript
const entityObj = new App.Vector({
  "url": "http://200.10.99.220:8080/hainan4.geojson", //支持本地绝对路径,本地相对路径,网络地址
  "zType": "z", //z: 文件中的z值+z; z+m:文件中的z值+m值+z; none:不使用文件中的高度,只用z;
  "z": 1500,  //高度偏移
  "geometryType": "polygon", //polygon, line, point
  "polygon": {
    "random": false,  //是否设置随机颜色
    "symbolField": "GDP", //样式配置属性,置空时所有要素使用geoFeatureSymbolArray中的第一组样式
    "symbolScheme": "NumRange", //EqualStr, ContainStr, EqualNum, NumRange
    "polygonFeatures": [
      {
        "symbolParams": "0,200",
        "featureStyle": {
          "ploygonStyle": "block", //类型: block
          "bExtrude": true, //是否拉伸
          "extrudeHeight": 800000, //图层整体拉伸高度
          "topColor": "00f1d0eb",
          "sideColor": "00f1d0eb",
          "bShowTop": true,
          "bShowSides": true
        }
      },
      {
        "symbolParams": "200,400",
        "featureStyle": {
          "ploygonStyle": "block", //类型: block
          "bExtrude": true, //是否拉伸
          "extrudeHeight": 800000, //图层整体拉伸高度
          "topColor": "00f1d0eb",
          "sideColor": "00f1d0eb",
          "bShowTop": true,
          "bShowSides": true
        }
      }
    ]
  }
});

// tip::: 向场景中添加实体
const res = await App.Scene.Add(entityObj);
```

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数名** | **类型** | **必填** | **含义** | **备注** |
| url | string | 是 | 数据文件地址 | 支持http地址和本地绝对路径两种模式：  [http://http://200.10.99.220:8080/hainan4.geojson](http://http//200.10.99.220:8080/hainan4.geojson)  file:///D:/Data/hainan4.geojson |
| ztype | string | 是 | 高度取值方式 | z: 文件中的z值+z; z+m:文件中的z值+m值+z; none:不使用文件中的高度,只用z; |
| z | string | 是 | 默认的高度偏移 | 单位：m |
| geometryType | string | 是 | 矢量要素类型 | 枚举值包含：polygen 多边形；ponit 点；line 线 |
| polygon | object | 是 | 线样式设置 |  |
| polygon.random | bool | 是 | 是否使用随机颜色 | true：所有要素使用随机颜色；false：所有要素使用指定的颜色 |
| polygon.symbolField | string | 是 | 样式匹配所选择的要素属性 | 矢量数据中的属性字段key，可置空，置空时默认选择polygonFeatures中定义的第一组样式 |
| polygon.symbolScheme | string | 是 | 属性匹配方式 | EqualStr：字符串精确匹配, ContainStr字符串关键字匹配, EqualNum 数值精确匹配, NumRange数值范围匹配 |
| polygon.polygonFeatures | array | 是 | 面样式列表 |  |
| polygon.polygonFeatures.symbolParams | string | 是 | 此样式所匹配的值 | 当为数字范围时“100,200”，代表值在100-200之间的要素使用此样式 |
| polygon.polygonFeatures.FeatureStyle | object | 是 | 面样式 |  |
| polygon.polygonFeatures.FeatureStyle.bShowTop | bool | 是 | 是否显示顶面 |  |
| polygon.polygonFeatures.FeatureStyle.bShowSides | bool | 是 | 是否显示侧边围栏 |  |
| polygon.polygonFeatures.FeatureStyle.sideColor | string | 是 | 侧边围栏颜色 | HEXA颜色 |
| polygon.polygonFeatures.FeatureStyle.topColor | string | 是 | 顶部颜色颜色 | HEXA颜色 |
| polygon.polygonFeatures.FeatureStyle.extrudeHeight | string | 是 | 拉伸高度 |  |
| polygon.polygonFeatures.FeatureStyle.bExtrude | string | 是 | 是否拉伸 |  |
| polygon.polygonFeatures.FeatureStyle.ploygonStyle | string | 是 | 外观样式 | 可选：Plane |

### 矢量图层通用行为（id: 726）

#### 更新图层样式

```javascript
const json = {
  "zType": "z", //z: 文件中的z值+z; z+m 文件中的z值+m值+z; none,不使用文件中的高度,只用z;目前只支持面
  "z": 1500, //如果是矢量线,点数据,需要对每个点单独计算高度叠加
  "geometryType": "polygon", //polygon, line, point
  "polygon": {
    "random": false,
    "symbolField": "GDP", //样式配置属性,置空时所有要素使用geoFeatureSymbolArray中的第一组样式
    "symbolScheme": "NumRange", //EqualStr, ContainStr, EqualNum, NumRange
    "polygonFeatures": [
      {
        "symbolParams": "200,400",
        "featureStyle": {
          "ploygonStyle": "block",
          "filledColor": "ff3250ff",
          "bOutline": true,
          "outlineColor": "a0ff9cff",
          "outlineWidth": 1,
          "bExtrude": true,
          "extrudeHeight": 1000000,
          "extrudeHeightField": "",
          "topColor": "adffb3ff",
          "bottomColor": "85fe55ff",
          "sideColor": "dcfedbff",
          "bShowTop": true,
          "bShowBottom": true,
          "bShowSides": true
        }
      },
      {
        "symbolParams": "400,600",
        "featureStyle": {
          "ploygonStyle": "block",
          "filledColor": "a997ffff",
          "bOutline": true,
          "outlineColor": "ffe57bff",
          "outlineWidth": 1,
          "bExtrude": true,
          "extrudeHeight": 600000,
          "extrudeHeightField": "",
          "topColor": "78e2ffff",
          "bottomColor": "c24bffff",
          "bSideColor": "11ff48ff",
          "bShowTop": true,
          "bShowBottom": true,
          "bShowSides": true
        }
      },
      {
        "symbolParams": "600,800",
        "featureStyle": {
          "ploygonStyle": "block",
          "filledColor": "fff8c0ff",
          "bOutline": true,
          "outlineColor": "3fff95ff",
          "outlineWidth": 1,
          "bExtrude": true,
          "extrudeHeight": 800000,
          "extrudeHeightField": "",
          "topColor": "0cfe85ff",
          "bottomColor": "ff3cfaff",
          "sideColor": "ebff4eff",
          "bShowTop": true,
          "bShowBottom": true,
          "bShowSides": true
        }
      }
    ]
  }
}

// tip::: 获取创建时缓存的对象
const object = cache.get('vector');

const res = await object.UpdateLayerStyle(json);

console.log(res);
```

#### 参数解释

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数名** | **类型** | **必填** | **含义** | **备注** |
| ztype | string | 是 | 高度取值方式 | z: 文件中的z值+z; z+m:文件中的z值+m值+z; none:不使用文件中的高度,只用z; |
| z | string | 是 | 默认的高度偏移 | 单位：m |
| geometryType | string | 是 | 矢量要素类型 | 枚举值包含：polygen 多边形；ponit 点；line 线 |
| polygon | object | 是 | 线样式设置 |  |
| polygon.random | bool | 是 | 是否使用随机颜色 | true：所有要素使用随机颜色；false：所有要素使用指定的颜色 |
| polygon.symbolField | string | 是 | 样式匹配所选择的要素属性 | 矢量数据中的属性字段key，可置空，置空时默认选择polygonFeatures中定义的第一组样式 |
| polygon.symbolScheme | string | 是 | 属性匹配方式 | EqualStr：字符串精确匹配, ContainStr字符串关键字匹配, EqualNum 数值精确匹配, NumRange数值范围匹配 |
| polygon.polygonFeatures | array | 是 | 线样式列表 |  |
| polygon.polygonFeatures.symbolParams | string | 是 | 此样式所匹配的值 | 当为数字范围时“100,200”，代表值在100-200之间的要素使用此样式 |
| polygon.polygonFeatures.FeatureStyle | object | 是 | 线样式 |  |
| polygon.polygonFeatures.FeatureStyle.bShowTop | bool | 是 | 是否采用像素单位 | 是否以像素为单位定义线的宽度，true时pointSize为像素，false时pointSize为米 |
| polygon.polygonFeatures.FeatureStyle.bShowSides | bool | 是 | 是否显示侧边围栏 |  |
| polygon.polygonFeatures.FeatureStyle.sideColor | string | 是 | 侧边围栏颜色 | HEXA颜色 |
| polygon.polygonFeatures.FeatureStyle.topColor | string | 是 | 顶部颜色颜色 | HEXA颜色 |
| polygon.polygonFeatures.FeatureStyle.extrudeHeight | string | 是 | 拉伸高度 |  |
| polygon.polygonFeatures.FeatureStyle.bExtrude | string | 是 | 是否拉伸 |  |
| polygon.polygonFeatures.FeatureStyle.ploygonStyle | string | 是 | 外观样式 | 可选：Plane |

#### 示例代码-更新线

```javascript
const json = {
  "zType": "z", //z: 文件中的z值+z; z+m 文件中的z值+m值+z; none,不使用文件中的高度,只用z;目前只支持面
  "z": 1500, //如果是矢量线,点数据,需要对每个点单独计算高度叠加
  "geometryType": "line", //polygon, line, point
  "polygon": {
    "random": false,
    "symbolField": "GDP", //样式配置属性,置空时所有要素使用geoFeatureSymbolArray中的第一组样式
    "symbolScheme": "NumRange", //EqualStr, ContainStr, EqualNum, NumRange
    "polygonFeatures": [
      {
        "symbolParams": "200,400",
        "featureStyle":{
          "pixelSize": false, //是否以像素为单位定义线宽
          "lineColor": "fe2767ff", //线的颜色
          "lineWidth": 5000, //线宽(单位: 米)
          "lineStyle": "plane" //plane, cylinder、luminescent、arrow、arrow2
        }
      },
      {
        "symbolParams": "400,600",
        "featureStyle":{
          "pixelSize": false, //是否以像素为单位定义线宽
          "lineColor": "ff0000ff", //线的颜色
          "lineWidth": 5000, //线宽(单位: 米)
          "lineStyle": "plane" //plane, cylinder、luminescent、arrow、arrow2
        }
      },
      {
        "symbolParams": "600,800",
        "featureStyle": {
          "pixelSize": false, //是否以像素为单位定义线宽
          "lineColor": "00ff00ff", //线的颜色
          "lineWidth": 5000, //线宽(单位: 米)
          "lineStyle": "plane" //plane, cylinder、luminescent、arrow、arrow2
        }
      }
    ]
  }
}

// tip::: 获取创建时缓存的对象
const object = cache.get('vector');

const res = await object.UpdateLayerStyle(json);

console.log(res);
```

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数名** | **类型** | **必填** | **含义** | **备注** |
| ztype | string | 是 | 高度取值方式 | z: 文件中的z值+z; z+m:文件中的z值+m值+z; none:不使用文件中的高度,只用z; |
| z | string | 是 | 默认的高度偏移 | 单位：m |
| geometryType | string | 是 | 矢量要素类型 | 枚举值包含：polygen 多边形；ponit 点；line 线 |
| line | object | 是 | 线样式设置 |  |
| line.random | bool | 是 | 是否使用随机颜色 | true：所有要素使用随机颜色；false：所有要素使用指定的颜色 |
| line.symbolField | string | 是 | 样式匹配所选择的要素属性 | 矢量数据中的属性字段key，可置空，置空时默认选择polygonFeatures中定义的第一组样式 |
| line.symbolScheme | string | 是 | 属性匹配方式 | EqualStr：字符串精确匹配, ContainStr字符串关键字匹配, EqualNum 数值精确匹配, NumRange数值范围匹配 |
| line.lineFeatures | array | 是 | 线样式列表 |  |
| line.lineFeatures.symbolParams | string | 是 | 此样式所匹配的值 | 当为数字范围时“100,200”，代表值在100-200之间的要素使用此样式 |
| line.lineFeatures.geoFeatureStyle | object | 是 | 线样式 |  |
| line.lineFeatures.geoFeatureStyle.PixelSize | bool | 是 | 是否采用像素单位 | 是否以像素为单位定义线的宽度，true时pointSize为像素，false时pointSize为米 |
| line.lineFeatures.geoFeatureStyle.lineColor | string | 是 | 线颜色 | HEXA颜色 |
| line.lineFeatures.geoFeatureStyle.lineWidth | string | 是 | 线的宽度 |  |
| line.lineFeatures.geoFeatureStyle.lineStyle | string | 是 | 线的外观样式 | 可选：Plane |

#### 示例代码-更新点

```javascript
const json = {
  "zType": "z", //z: 文件中的z值+z; z+m 文件中的z值+m值+z; none,不使用文件中的高度,只用z;目前只支持面
  "z": 1500, //如果是矢量线,点数据,需要对每个点单独计算高度叠加
  "geometryType": "point", //polygon, line, point
  "polygon": {
    "random": false,
    "symbolField": "GDP", //样式配置属性,置空时所有要素使用geoFeatureSymbolArray中的第一组样式
    "symbolScheme": "NumRange", //EqualStr, ContainStr, EqualNum, NumRange
    "polygonFeatures": [
      {
        "symbolParams": "200,400",
        "featureStyle":{
          "pixelSize": false, //是否以像素为单位定义点的大小
          "pointColor": "4cffebff", //点的颜色
          "pointSize": 30000, //点的大小(单位: 米)
          "pointStyle": "circle", //circle, vertebral、needle、column、ripples
          "text": ["GDP","ffdbedff","20"]
        }
      },
      {
        "symbolParams": "400,600",
        "featureStyle":{
          "pixelSize": false, //是否以像素为单位定义点的大小
          "pointColor": "ff00ebff", //点的颜色
          "pointSize": 30000, //点的大小(单位: 米)
          "pointStyle": "circle", //circle, vertebral、needle、column、ripples
          "text": ["GDP","ffdbedff","20"]
        }
      },
      {
        "symbolParams": "600,800",
        "featureStyle":{
          "pixelSize": false, //是否以像素为单位定义点的大小
          "pointColor": "4cffebff", //点的颜色
          "pointSize": 30000, //点的大小(单位: 米)
          "pointStyle": "circle", //circle, vertebral、needle、column、ripples
          "text": ["GDP","ed004cff","20"]
        }
    ]
  }
}

// tip::: 获取创建时缓存的对象
const object = cache.get('vector');

const res = await object.UpdateLayerStyle(json);

console.log(res);
```

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数名** | **类型** | **必填** | **含义** | **备注** |
| ztype | string | 是 | 高度取值方式 | z: 文件中的z值+z; z+m:文件中的z值+m值+z; none:不使用文件中的高度,只用z; |
| z | string | 是 | 默认的高度偏移 | 单位：m |
| geometryType | string | 是 | 矢量要素类型 | 枚举值包含：polygen 多边形；ponit 点；line 线 |
| point | object | 是 | 点样式设置 |  |
| point.random | bool | 是 | 是否使用随机颜色 | true：所有要素使用随机颜色；false：所有要素使用指定的颜色 |
| point.symbolField | string | 是 | 样式匹配所选择的要素属性 | 矢量数据中的属性字段key，可置空，置空时默认选择polygonFeatures中定义的第一组样式 |
| point.symbolScheme | string | 是 | 属性匹配方式 | EqualStr：字符串精确匹配, ContainStr字符串关键字匹配, EqualNum 数值精确匹配, NumRange数值范围匹配 |
| point.pointFeatures | array | 是 | 点样式列表 |  |
| point.pointFeatures.symbolParams | string | 是 | 此样式所匹配的值 | 当为数字范围时“100,200”，代表值在100-200之间的要素使用此样式 |
| point.pointFeatures.featureStyle | object | 是 | 点样式 |  |
| point.pointFeatures.featureStyle.PixelSize | bool | 是 | 是否采用像素单位 | 是否以像素为单位定义点大小，true时pointSize为像素，false时pointSize为米 |
| point.pointFeatures.featureStyle.pointColor | string | 是 | 点颜色 | HEXA颜色 |
| point.pointFeatures.featureStyle.pointSize | string | 是 | 点的尺寸 |  |
| point.pointFeatures.featureStyle.pointStyle | string | 是 | 点的外观样式 | 可选：Circle |
| point.pointFeatures.featureStyle.Text | array | 是 | 点上文字信息 | ["GDP, "ff0000ff", "30"] 三个元素分别代表文本内容关联到矢量数据的属性key，文字颜色以及文字大小 |

#### 显示/隐藏元素

本接口用于显示/隐藏图层中的元素，wfs、矢量图层有效

```javascript
const json = {
  "fids": ["58", "61"], //元素fid，点击元素获取
  "bVisible": false //true: 显示; false: 隐藏
}

// tip::: 获取创建时缓存的对象
const object = cache.get('vector');

const res = await object.SetFeatureVisible(json);

console.log(res);
```

#### 聚焦元素

本接口用于聚焦到图层中的元素，支持聚焦多个元素

```javascript
onst json = {
  "rotation": {
    "pitch": -60, //俯仰角;取值范围[-90~0]
    "yaw": 0, //偏航角;取值范围[-180~180](0:东; 90:南; -90:北)
    "roll": 0 //翻滚角;取值范围[-180~180]
  },
  "distanceFactor": 0.2, //视野参数范围[0.1~1]; 占满屏幕百分比
  "flyTime": 1, //过渡时长(单位:秒)
  "fids": ["58","59"] //元素fid
};

// tip::: 获取创建时缓存的对象
const object = cache.get('vector');

const res = await object.SetFeatureFocus(json);

console.log(res);
```

#### 高亮元素

本接口用于高亮图层中的元素，支持同时高亮多个元素

```javascript
const json = {
  "fids": ["58", "61"], //元素id
  "bHighLight": true, //true: 高亮; false: 不高亮
  "color": "26b4ffff", //颜色(HEXA颜色值)
}

// tip::: 获取创建时缓存的对象
const object = cache.get('vector');

const res = await object.SetFeatureHighLight(json);

console.log(res);
```

#### 获取元素信息

```javascript
const json = {
  "fid": ["58"]
}

// tip::: 获取创建时缓存的对象
const object = cache.get('vector');

const res = await object.GetFeatureProperty(json);

console.log(res);
```

回调：

```javascript
{
  "success": true,
  "message": "",
  "result": [
    {
      "fids": [
        58
      ],
      "selectionProperty": {
        "properties": {
          "省代码": "460000",
          "省": "海南省",
          "市代码": "469001",
          "市": "五指山市",
          "类型": "省直辖县",
          "gdp": "260"
        }
      }
    }
  ]
}
```

#### 设置图层偏移

图层,当模式为add时有效

```javascript
const json = [8000, 8000, 5000] //X,Y,Z轴偏移量(单位: cm)

// 获取创建时缓存的对象
const object = cache.get('vector');

const res = await object.SetLayerOffset(json);
```

#### 设置图层旋转

设置图层旋转,当模式为add时有效

```javascript
const json = {
  "rotation": {
    "pitch": 0, //俯仰角;取值范围[-180~180]
    "yaw": 30, //偏航角;取值范围[-180~180]
    "roll": 0 //翻滚角;取值范围[-180~180]
  }
};

// 获取创建时缓存的对象
const object = cache.get('vector');

const res = await object.SetLayerRotation(json);
```

## （高级版）OGC服务

### WMS（id: 867）

#### 创建WMS图层

```javascript
const entityObj = new App.AesRTWMS({
  "url": "http://172.31.10.71:8081/geoserver/ows",
  "heads": {}, //[可选]
  "model": "replace", //cover:覆盖地形贴图, add:贴花,height: 高程
  "layerId": "ne:countries",  //图层ID
  "crs": "EPSG:4326",  //投影系
  "style": "default" //[可选]  图层样式（此参数为服务端定义）
});

// tip::: 向场景中添加实体
const res = await App.Scene.Add(entityObj);
console.log(res);

// tip::: 缓存全局对象,用于后续操作
cache.set('wms', entityObj);
```

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数名** | **类型** | **必填** | **含义** | **备注** |
| url | string | 是 | WMS服务地址 | 目前不支持自签HTTPS证书 |
| heads | object | 否 | 接口请求heads | 如果无需heads，可以省略 |
| model | string | 是 | 渲染模式 | cover: 覆盖地形贴图, add:平面渲染，height: 修改地形高程 |
| layerId | string | 是 | 图层ID | 图层ID，由服务端定义 |
| crs | string | 是 | 投影系 | 支持EPSG:4326/3857/4490 |
| style | string | 否 | 图层样式 | 图层样式（此参数为服务端定义） |

#### 获取WMS图层列表

```javascript
const url = 'http://47.108.200.15:8080/geoserver/ows?service=WMS&version=1.3.0&request=GetCapabilities'

const res = await App.aesrt.GetWMSLayerList(url);

console.warn(res);
```

返回内容：

```javascript
{
    "success": true,
    "result": {
        "version": "1.3.0",
        "Service": {
            "Name": "WMS",
            "Title": "GeoServer Web Map Service",
            "Abstract": "A compliant implementation of WMS plus most of the SLD extension (dynamic styling). Can also generate PDF, SVG, KML, GeoRSS",
            "KeywordList": [
                "WMS",
                "GEOSERVER"
            ],
            "OnlineResource": "http://geoserver.org",
            "ContactInformation": {
                "ContactPersonPrimary": {
                    "ContactPerson": "Claudius Ptolomaeus",
                    "ContactOrganization": "OSGeo"
                },
                "ContactPosition": "Chief Geographer",
                "ContactAddress": {
                    "AddressType": "Work",
                    "Address": "",
                    "City": "Alexandria",
                    "StateOrProvince": "Egypt",
                    "PostCode": "",
                    "Country": "Roman Empire"
                },
                "ContactVoiceTelephone": "",
                "ContactFacsimileTelephone": "",
                "ContactElectronicMailAddress": "claudius.ptolomaeus@mercury.olympus.gov"
            },
            "Fees": "NONE",
            "AccessConstraints": "NONE"
        },
        "Capability": {
            "Request": {
                "GetCapabilities": {
                    "Format": [
                        "text/xml"
                    ],
                    "DCPType": [
                        {
                            "HTTP": {
                                "Get": {
                                    "OnlineResource": "http://47.108.200.15:8080/geoserver/ows?SERVICE=WMS&"
                                },
                                "Post": {
                                    "OnlineResource": "http://47.108.200.15:8080/geoserver/ows?SERVICE=WMS&"
                                }
                            }
                        }
                    ]
                },
                "GetMap": {
                    "Format": [
                        "image/png",
                        "application/atom+xml",
                        "application/json;type=utfgrid",
                        "application/pdf",
                        "application/rss+xml",
                        "application/vnd.google-earth.kml+xml",
                        "application/vnd.google-earth.kml+xml;mode=networklink",
                        "application/vnd.google-earth.kmz",
                        "image/geotiff",
                        "image/geotiff8",
                        "image/gif",
                        "image/jpeg",
                        "image/png; mode=8bit",
                        "image/svg+xml",
                        "image/tiff",
                        "image/tiff8",
                        "image/vnd.jpeg-png",
                        "image/vnd.jpeg-png8",
                        "text/html; subtype=openlayers",
                        "text/html; subtype=openlayers2",
                        "text/html; subtype=openlayers3"
                    ],
                    "DCPType": [
                        {
                            "HTTP": {
                                "Get": {
                                    "OnlineResource": "http://47.108.200.15:8080/geoserver/ows?SERVICE=WMS&"
                                }
                            }
                        }
                    ]
                },
                "GetFeatureInfo": {
                    "Format": [
                        "text/plain",
                        "application/vnd.ogc.gml",
                        "text/xml",
                        "application/vnd.ogc.gml/3.1.1",
                        "text/xml; subtype=gml/3.1.1",
                        "text/html",
                        "application/json"
                    ],
                    "DCPType": [
                        {
                            "HTTP": {
                                "Get": {
                                    "OnlineResource": "http://47.108.200.15:8080/geoserver/ows?SERVICE=WMS&"
                                }
                            }
                        }
                    ]
                }
            },
            "Exception": [
                "XML",
                "INIMAGE",
                "BLANK",
                "JSON"
            ],
            "Layer": {
                "Title": "GeoServer Web Map Service",
                "Abstract": "A compliant implementation of WMS plus most of the SLD extension (dynamic styling). Can also generate PDF, SVG, KML, GeoRSS",
                "CRS": [
                    "CRS:27",
                    "CRS:83",
                    "CRS:84",
                    "EPSG:4396"
                ],
                "EX_GeographicBoundingBox": [
                    -180,
                    -90,
                    180,
                    90
                ],
                "BoundingBox": [
                    {
                        "extent": [
                            -180,
                            -90,
                            180,
                            90
                        ],
                        "res": [
                            null,
                            null
                        ],
                        "crs": "CRS:84"
                    }
                ],
                "Layer": [
                    {
                        "Name": "spearfish",
                        "Title": "Spearfish",
                        "Abstract": "Spearfish City in Lawrence County, South Dakota\r\n\r\nThe area covered by the data set is in the vicinity of Spearfish and includes a majority of the Black Hills National Forest (i.e., Mount Rushmore).",
                        "KeywordList": [],
                        "CRS": [                    
                            "EPSG:26713",
                            "AUTO:42001",
                            "AUTO:42002",
                            "AUTO:42003",
                            "AUTO:42004"
                        ],
                        "EX_GeographicBoundingBox": [
                            -103.877932069774,
                            44.37253205619695,
                            -103.62280482877419,
                            44.50241740988299
                        ],
                        "BoundingBox": [
                            {
                                "extent": [
                                    -103.877932069774,
                                    44.37253205619695,
                                    -103.62280482877419,
                                    44.50241740988299
                                ],
                                "res": [
                                    null,
                                    null
                                ],
                                "crs": "CRS:84"
                            },
                            {
                                "extent": [
                                    589425.9342365642,
                                    4913959.224611808,
                                    609518.6719560538,
                                    4928082.949945881
                                ],
                                "res": [
                                    null,
                                    null
                                ],
                                "crs": "EPSG:26713"
                            }
                        ],
                        "Style": [
                            {
                                "Name": "default-style-spearfish",
                                "Title": "spearfish style",
                                "Abstract": "Default style for spearfish layer",
                                "LegendURL": [
                                    {
                                        "Format": "image/png",
                                        "OnlineResource": "http://47.108.200.15:8080/geoserver/ows?service=WMS&version=1.3.0&request=GetLegendGraphic&format=image%2Fpng&width=20&height=20&layer=spearfish",
                                        "size": [
                                            20,
                                            20
                                        ]
                                    }
                                ]
                            }
                        ],
                        "queryable": true,
                        "opaque": false,
                        "noSubsets": false
                    },
                    {
                        "Name": "tasmania",
                        "Title": "Tasmania",
                        "Abstract": "Tasmania Australia from Digital Chart of the World.",
                        "KeywordList": [],
                        "CRS": [                  
                            "EPSG:26713",
                            "AUTO:42001",
                            "AUTO:42002",
                            "AUTO:42003",
                            "AUTO:42004"
                        ],
                        "EX_GeographicBoundingBox": [
                            143.83482400000003,
                            -43.648056,
                            148.47914100000003,
                            -39.573891
                        ],
                        "BoundingBox": [
                            {
                                "extent": [
                                    143.83482400000003,
                                    -43.648056,
                                    148.47914100000003,
                                    -39.573891
                                ],
                                "res": [
                                    null,
                                    null
                                ],
                                "crs": "CRS:84"
                            },
                            {
                                "extent": [
                                    -43.648056,
                                    143.83482400000003,
                                    -39.573891,
                                    148.47914100000003
                                ],
                                "res": [
                                    null,
                                    null
                                ],
                                "crs": "EPSG:4326"
                            }
                        ],
                        "Style": [
                            {
                                "Name": "default-style-tasmania",
                                "Title": "tasmania style",
                                "Abstract": "Default style for tasmania layer",
                                "LegendURL": [
                                    {
                                        "Format": "image/png",
                                        "OnlineResource": "http://47.108.200.15:8080/geoserver/ows?service=WMS&version=1.3.0&request=GetLegendGraphic&format=image%2Fpng&width=20&height=20&layer=tasmania",
                                        "size": [
                                            20,
                                            20
                                        ]
                                    }
                                ]
                            }
                        ],
                        "queryable": true,
                        "opaque": false,
                        "noSubsets": false
                    }
                ]
            }
        }
    }
}
```

#### 设置图层偏移

图层,当模式为add时有效

```javascript
const json = [8000, 8000, 5000] //X,Y,Z轴偏移量(单位: cm)

// 获取创建时缓存的对象
const object = cache.get('wms');

const res = await object.SetLayerOffset(json);
```

#### 设置图层旋转

设置图层旋转,当模式为add时有效

```javascript
const json = {
  "rotation": {
    "pitch": 0, //俯仰角;取值范围[-180~180]
    "yaw": 30, //偏航角;取值范围[-180~180]
    "roll": 0 //翻滚角;取值范围[-180~180]
  }
};

// 获取创建时缓存的对象
const object = cache.get('wms');

const res = await object.SetLayerRotation(json);
```

#### 将图层置于最上层

将图层显示到最上方,当模式为cover时有效

```javascript
// 获取创建时缓存的对象
const object = cache.get('wms');
const res = await object.SetLayerToTop();
```

### WMTS（id: 868）

#### 创建WMTS图层

```javascript
const entityObj = new App.AesRTWMTS({
  "url": "http://172.31.10.107:18789/geoserver/gwc/service/wmts",
  "heads": {}, //[可选]
  "model": "add", //cover:覆盖地形贴图, add:贴花,height: 高程
  "layerId": "gisAPI:hainan_mainland",
  "crs": "EPSG:900913",
  "style": "polygon", //[可选]
  "tileMatrixLabels": [  //图层标签
    "EPSG:900913:0",
    "EPSG:900913:1",
    "EPSG:900913:2",
    "EPSG:900913:3",
    "EPSG:900913:4",
    "EPSG:900913:5",
    "EPSG:900913:6",
    "EPSG:900913:7",
    "EPSG:900913:8",
    "EPSG:900913:9",
    "EPSG:900913:10",
    "EPSG:900913:11",
    "EPSG:900913:12",
    "EPSG:900913:13",
    "EPSG:900913:14",
    "EPSG:900913:15",
    "EPSG:900913:16",
    "EPSG:900913:17",
    "EPSG:900913:18",
    "EPSG:900913:19",
    "EPSG:900913:20",
    "EPSG:900913:21",
    "EPSG:900913:22",
    "EPSG:900913:23",
    "EPSG:900913:24",
    "EPSG:900913:25",
    "EPSG:900913:26",
    "EPSG:900913:27",
    "EPSG:900913:28",
    "EPSG:900913:29",
    "EPSG:900913:30"
  ]
});

// tip::: 向场景中添加实体
const res = await App.Scene.Add(entityObj);
console.log(res);

// tip::: 缓存全局对象,用于后续操作
cache.set('wmts', entityObj);
```

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数名** | **类型** | **必填** | **含义** | **备注** |
| url | string | 是 | WMTS服务地址 | 目前不支持自签HTTPS证书 |
| heads | object | 否 | 接口请求heads | 如果无需heads，可以省略 |
| model | string | 是 | 渲染模式 | cover: 覆盖地形贴图, add:平面渲染，height: 修改地形高程 |
| layerId | string | 是 | 图层ID | 图层ID，由服务端定义 |
| crs | string | 是 | 投影系 | 支持EPSG:4326/3857/4490/900913 |
| tileMatrixLabels | object | 是 | 图层标签 | 图层标签（此参数为服务端定义）  一般为 EPSG:XXXX:1-30或 1-30 |

#### 获取WMTS图层列表

```javascript
const url = 'https://t0.tianditu.gov.cn/img_w/wmts?request=GetCapabilities&service=wmts'
const res = await App.aesrt.GetWMTSLayerList(url);
console.log(res);
```

回调：

```javascript
{
  "success": true,
  "result": {
    "ServiceIdentification": {
      "Title": "GeoServer Web Map Tile Service",
      "Abstract": "A compliant implementation of WMTS service.",
      "ServiceType": "OGC WMTS",
      "ServiceTypeVersion": "1.0.0",
      "Fees": "NONE",
      "AccessConstraints": "NONE"
    },
    "ServiceProvider": {
      "ProviderName": "http://geoserver.org/com",
      "ProviderSite": "http://geoserver.org",
      "ServiceContact": {
        "IndividualName": "Claudius Ptolomaeus",
        "PositionName": "Chief Geographer",
        "ContactInfo": {
          "Address": {
            "City": "Alexandria",
            "Country": "Roman Empire",
            "ElectronicMailAddress": "claudius.ptolomaeus@mercury.olympus.gov"
          }
        }
      }
    },
    "OperationsMetadata": {
      "GetCapabilities": {
        "DCP": {
          "HTTP": {
            "Get": [
              {
                "href": "http://47.108.200.15:8080/geoserver/gwc/service/wmts?",
                "Constraint": [
                  {
                    "name": "GetEncoding",
                    "AllowedValues": {
                      "Value": [
                        "KVP"
                      ]
                    }
                  }
                ]
              }
            ]
          }
        }
      },
      "GetTile": {
        "DCP": {
          "HTTP": {
            "Get": [
              {
                "href": "http://47.108.200.15:8080/geoserver/gwc/service/wmts?",
                "Constraint": [
                  {
                    "name": "GetEncoding",
                    "AllowedValues": {
                      "Value": [
                        "KVP"
                      ]
                    }
                  }
                ]
              }
            ]
          }
        }
      },
      "GetFeatureInfo": {
        "DCP": {
          "HTTP": {
            "Get": [
              {
                "href": "http://47.108.200.15:8080/geoserver/gwc/service/wmts?",
                "Constraint": [
                  {
                    "name": "GetEncoding",
                    "AllowedValues": {
                      "Value": [
                        "KVP"
                      ]
                    }
                  }
                ]
              }
            ]
          }
        }
      }
    },
    "version": "1.0.0",
    "Contents": {
      "Layer": [
        {
          "Title": "Pk50095",
          "Abstract": "Pk50095 is a raster file accompanied by a spatial data file.",
          "WGS84BoundingBox": [
            12.99944682265046,
            46.722110379286,
            13.308182612644663,
            46.91359611878293
          ],
          "Identifier": "nurc:Pk50095",
          "Style": [
            {
              "Identifier": "raster",
              "LegendURL": [
                {
                  "format": "image/png",
                  "href": "http://47.108.200.15:8080/geoserver/ows?service=WMS&request=GetLegendGraphic&version=1.1.0&format=image%2Fpng&width=20&height=20&layer=nurc%3APk50095"
                }
              ],
              "isDefault": true
            }
          ],
          "Format": [
            "image/png",
            "image/jpeg"
          ],
          "TileMatrixSetLink": [
            {
              "TileMatrixSet": "EPSG:4326",
              "TileMatrixSetLimits": [
                {
                  "TileMatrix": "EPSG:4326:0",
                  "MinTileRow": 0,
                  "MaxTileRow": 0,
                  "MinTileCol": 1,
                  "MaxTileCol": 1
                },
                {
                  "TileMatrix": "EPSG:4326:1",
                  "MinTileRow": 0,
                  "MaxTileRow": 0,
                  "MinTileCol": 2,
                  "MaxTileCol": 2
                },
                {
                  "TileMatrix": "EPSG:4326:2",
                  "MinTileRow": 0,
                  "MaxTileRow": 0,
                  "MinTileCol": 4,
                  "MaxTileCol": 4
                },
                {
                  "TileMatrix": "EPSG:4326:3",
                  "MinTileRow": 1,
                  "MaxTileRow": 1,
                  "MinTileCol": 8,
                  "MaxTileCol": 8
                },
                {
                  "TileMatrix": "EPSG:4326:4",
                  "MinTileRow": 3,
                  "MaxTileRow": 3,
                  "MinTileCol": 17,
                  "MaxTileCol": 17
                },
                {
                  "TileMatrix": "EPSG:4326:5",
                  "MinTileRow": 7,
                  "MaxTileRow": 7,
                  "MinTileCol": 34,
                  "MaxTileCol": 34
                },
                {
                  "TileMatrix": "EPSG:4326:6",
                  "MinTileRow": 15,
                  "MaxTileRow": 15,
                  "MinTileCol": 68,
                  "MaxTileCol": 68
                }
              ]
            }
          ],
          "ResourceURL": [
            {
              "format": "image/png",
              "template": "http://47.108.200.15:8080/geoserver/gwc/service/wmts/rest/nurc:Pk50095/{style}/{TileMatrixSet}/{TileMatrix}/{TileRow}/{TileCol}?format=image/png",
              "resourceType": "tile"
            },
            {
              "format": "image/jpeg",
              "template": "http://47.108.200.15:8080/geoserver/gwc/service/wmts/rest/nurc:Pk50095/{style}/{TileMatrixSet}/{TileMatrix}/{TileRow}/{TileCol}?format=image/jpeg",
              "resourceType": "tile"
            },
            {
              "format": "text/plain",
              "template": "http://47.108.200.15:8080/geoserver/gwc/service/wmts/rest/nurc:Pk50095/{style}/{TileMatrixSet}/{TileMatrix}/{TileRow}/{TileCol}/{J}/{I}?format=text/plain",
              "resourceType": "FeatureInfo"
            }
          ]
        },
        {
          "Title": "Spearfish restricted areas",
          "Abstract": "Sample data from GRASS, restricted areas, Spearfish, South Dakota, USA",
          "WGS84BoundingBox": [
            -103.85050800698859,
            44.394454205976395,
            -103.7473505102483,
            44.4822481811633
          ],
          "Identifier": "sf:restricted",
          "Style": [
            {
              "Identifier": "polygon",
              "LegendURL": [
                {
                  "format": "image/png",
                  "href": "http://47.108.200.15:8080/geoserver/ows?service=WMS&request=GetLegendGraphic&version=1.1.0&format=image%2Fpng&width=20&height=20&layer=sf%3Arestricted&style=polygon"
                }
              ],
              "isDefault": false
            },
            {
              "Identifier": "restricted",
              "LegendURL": [
                {
                  "format": "image/png",
                  "href": "http://47.108.200.15:8080/geoserver/ows?service=WMS&request=GetLegendGraphic&version=1.1.0&format=image%2Fpng&width=20&height=20&layer=sf%3Arestricted"
                }
              ],
              "isDefault": true
            }
          ],
          "Format": [
            "image/png",
            "image/jpeg"
          ],
          "TileMatrixSetLink": [
            {
              "TileMatrixSet": "EPSG:4326",
              "TileMatrixSetLimits": [
                {
                  "TileMatrix": "EPSG:4326:0",
                  "MinTileRow": 0,
                  "MaxTileRow": 0,
                  "MinTileCol": 0,
                  "MaxTileCol": 0
                },
                {
                  "TileMatrix": "EPSG:4326:1",
                  "MinTileRow": 0,
                  "MaxTileRow": 0,
                  "MinTileCol": 0,
                  "MaxTileCol": 0
                }
              ]
            },
            {
              "TileMatrixSet": "EPSG:900913",
              "TileMatrixSetLimits": [
                {
                  "TileMatrix": "EPSG:900913:0",
                  "MinTileRow": 0,
                  "MaxTileRow": 0,
                  "MinTileCol": 0,
                  "MaxTileCol": 0
                },
                {
                  "TileMatrix": "EPSG:900913:1",
                  "MinTileRow": 0,
                  "MaxTileRow": 0,
                  "MinTileCol": 0,
                  "MaxTileCol": 0
                },
                {
                  "TileMatrix": "EPSG:900913:2",
                  "MinTileRow": 1,
                  "MaxTileRow": 1,
                  "MinTileCol": 0,
                  "MaxTileCol": 0
                }
              ]
            }
          ],
          "ResourceURL": [
            {
              "format": "image/png",
              "template": "http://47.108.200.15:8080/geoserver/gwc/service/wmts/rest/sf:restricted/{style}/{TileMatrixSet}/{TileMatrix}/{TileRow}/{TileCol}?format=image/png",
              "resourceType": "tile"
            },
            {
              "format": "image/jpeg",
              "template": "http://47.108.200.15:8080/geoserver/gwc/service/wmts/rest/sf:restricted/{style}/{TileMatrixSet}/{TileMatrix}/{TileRow}/{TileCol}?format=image/jpeg",
              "resourceType": "tile"
            },
            {
              "format": "text/plain",
              "template": "http://47.108.200.15:8080/geoserver/gwc/service/wmts/rest/sf:restricted/{style}/{TileMatrixSet}/{TileMatrix}/{TileRow}/{TileCol}/{J}/{I}?format=text/plain",
              "resourceType": "FeatureInfo"
            },
            {
              "format": "application/vnd.ogc.gml",
              "template": "http://47.108.200.15:8080/geoserver/gwc/service/wmts/rest/sf:restricted/{style}/{TileMatrixSet}/{TileMatrix}/{TileRow}/{TileCol}/{J}/{I}?format=application/vnd.ogc.gml",
              "resourceType": "FeatureInfo"
            },
            {
              "format": "text/xml",
              "template": "http://47.108.200.15:8080/geoserver/gwc/service/wmts/rest/sf:restricted/{style}/{TileMatrixSet}/{TileMatrix}/{TileRow}/{TileCol}/{J}/{I}?format=text/xml",
              "resourceType": "FeatureInfo"
            },
            {
              "format": "application/vnd.ogc.gml/3.1.1",
              "template": "http://47.108.200.15:8080/geoserver/gwc/service/wmts/rest/sf:restricted/{style}/{TileMatrixSet}/{TileMatrix}/{TileRow}/{TileCol}/{J}/{I}?format=application/vnd.ogc.gml/3.1.1",
              "resourceType": "FeatureInfo"
            }
          ]
        }
      ],
      "TileMatrixSet": [
        {
          "Identifier": "EPSG:4326",
          "SupportedCRS": "urn:ogc:def:crs:EPSG::4326",
          "TileMatrix": [
            {
              "Identifier": "EPSG:4326:0",
              "ScaleDenominator": 279541132.0143589,
              "TopLeftCorner": [
                90,
                -180
              ],
              "TileWidth": 256,
              "TileHeight": 256,
              "MatrixWidth": 2,
              "MatrixHeight": 1
            },
            {
              "Identifier": "EPSG:4326:1",
              "ScaleDenominator": 139770566.00717944,
              "TopLeftCorner": [
                90,
                -180
              ],
              "TileWidth": 256,
              "TileHeight": 256,
              "MatrixWidth": 4,
              "MatrixHeight": 2
            }
          ]
        },
        {
          "Identifier": "EPSG:900913",
          "SupportedCRS": "urn:ogc:def:crs:EPSG::900913",
          "TileMatrix": [
            {
              "Identifier": "EPSG:900913:0",
              "ScaleDenominator": 559082263.9508929,
              "TopLeftCorner": [
                -20037508.34,
                20037508
              ],
              "TileWidth": 256,
              "TileHeight": 256,
              "MatrixWidth": 1,
              "MatrixHeight": 1
            },
            {
              "Identifier": "EPSG:900913:1",
              "ScaleDenominator": 279541131.97544646,
              "TopLeftCorner": [
                -20037508.34,
                20037508
              ],
              "TileWidth": 256,
              "TileHeight": 256,
              "MatrixWidth": 2,
              "MatrixHeight": 2
            }
          ]
        }
      ]
    }
  }
}
```

#### 设置图层偏移

图层,当模式为add时有效

```javascript
const json = [8000, 8000, 5000] //X,Y,Z轴偏移量(单位: cm)

// 获取创建时缓存的对象
const object = cache.get('wmts');

const res = await object.SetLayerOffset(json);
```

#### 设置图层旋转

设置图层旋转,当模式为add时有效

```javascript
const json = {
  "rotation": {
    "pitch": 0, //俯仰角;取值范围[-180~180]
    "yaw": 30, //偏航角;取值范围[-180~180]
    "roll": 0 //翻滚角;取值范围[-180~180]
  }
};

// 获取创建时缓存的对象
const object = cache.get('wmts');

const res = await object.SetLayerRotation(json);
```

#### 将图层置于最上层

将图层显示到最上方,当模式为cover时有效

```javascript
// 获取创建时缓存的对象
const object = cache.get('wmts');
const res = await object.SetLayerToTop();
```

### WFS（id: 869）

#### 添加WFS图层-多边形

```javascript
const entityObj = new App.AesRTWFS({
  "url": "http://172.31.10.107:18789/geoserver/ows", //支持本地绝对路径,本地相对路径,网络地址
  "type": "wfs",
  "zType": "z", //z: 数据中的z值+z; z+m 数据中的z值+m值+z; none,不使用数据中的高度,只用z;目前只支持面
  "z": 5000, //如果是矢量线,点数据,对每个点单独计算高度叠加
  "layerId": "gisAPI:hainan4",
  "geometryType": "polygon", //polygon, line, point
  "polygon": {
    "random": false,
    "symbolField": "GDP", //样式配置属性,置空时所有要素使用geoFeatureSymbolArray中的第一组样式
    "symbolScheme": "NumRange", //EqualStr, ContainStr, EqualNum, NumRange
    "polygonFeatures": [
      {
        "symbolParams": "0,200",
        "featureStyle": {
          "ploygonStyle": "block", //类型: box, stripe
          "filledColor": "f0ff70ff", //多边形填充颜色
          "bOutline": true, //是否显示轮廓
          "outlineColor": "91ffd7ff", //轮廓颜色
          "outlineWidth": 1, //轮廓宽度
          "bExtrude": true, //是否拉伸
          "extrudeHeight": 9500, //图层整体拉伸高度
          "extrudeHeightField": "",
          "topColor": "12fbffff",
          "bottomColor": "4eff42ff",
          "sideColor": "ff66faff",
          "bShowTop": true,
          "bShowBottom": true,
          "bShowSides": true
        }
      },
      {
        "symbolParams": "200,400",
        "featureStyle": {
          "ploygonStyle": "block",
          "filledColor": "9bc7feff",
          "bOutline": true,
          "outlineColor": "9a8affff",
          "outlineWidth": 1,
          "bExtrude": true,
          "extrudeHeight": 6500,
          "extrudeHeightField": "",
          "topColor": "5072ffff",
          "bottomColor": "ff9350ff",
          "sideColor": "75fdfeff",
          "bShowTop": true,
          "bShowBottom": true,
          "bShowSides": true
        }
      },
      {
        "symbolParams": "400,600",
        "featureStyle": {
          "ploygonStyle": "block",
          "filledColor": "fe479aff",
          "bOutline": true,
          "outlineColor": "ffc124ff",
          "outlineWidth": 1,
          "bExtrude": true,
          "extrudeHeight": 4500,
          "extrudeHeightField": "",
          "topColor": "ebffaaff",
          "bottomColor": "cc28ffff",
          "bSideColor": "f643ffff",
          "bShowTop": true,
          "bShowBottom": true,
          "bShowSides": true
        }
      }
    ]
  }
});

// tip::: 向场景中添加实体
const res = await App.Scene.Add(entityObj);
console.log(res);

// tip::: 缓存全局对象,用于后续操作
cache.set('wfs', entityObj);
```

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数名** | **类型** | **必填** | **含义** | **备注** |
| url | string | 是 | WFS服务地址 | 目前不支持自签的HTTPS证书 |
| type | string | 是 | WFS | WFS 固定值 |
| layerId | string | 是 | 图层ID | 服务端定义的图层ID |
| ztype | string | 是 | 高度取值方式 | z: 文件中的z值+z; z+m:文件中的z值+m值+z; none:不使用文件中的高度,只用z; |
| z | string | 是 | 默认的高度偏移 | 单位：m |
| geometryType | string | 是 | 矢量要素类型 | 枚举值包含：polygen 多边形；ponit 点；line 线 |
| polygon | object | 是 | 线样式设置 |  |
| polygon.random | bool | 是 | 是否使用随机颜色 | true：所有要素使用随机颜色；false：所有要素使用指定的颜色 |
| polygon.symbolField | string | 是 | 样式匹配所选择的要素属性 | 矢量数据中的属性字段key，可置空，置空时默认选择polygonFeatures中定义的第一组样式 |
| polygon.symbolScheme | string | 是 | 属性匹配方式 | EqualStr：字符串精确匹配, ContainStr字符串关键字匹配, EqualNum 数值精确匹配, NumRange数值范围匹配 |
| polygon.polygonFeatures | array | 是 | 面样式列表 |  |
| polygon.polygonFeatures.symbolParams | string | 是 | 此样式所匹配的值 | 当为数字范围时“100,200”，代表值在100-200之间的要素使用此样式 |
| polygon.polygonFeatures.FeatureStyle | object | 是 | 面样式 |  |
| polygon.polygonFeatures.FeatureStyle.bShowTop | bool | 是 | 是否显示顶面 |  |
| polygon.polygonFeatures.FeatureStyle.bShowSides | bool | 是 | 是否显示侧边围栏 |  |
| polygon.polygonFeatures.FeatureStyle.sideColor | string | 是 | 侧边围栏颜色 | HEXA颜色 |
| polygon.polygonFeatures.FeatureStyle.topColor | string | 是 | 顶部颜色颜色 | HEXA颜色 |
| polygon.polygonFeatures.FeatureStyle.extrudeHeight | string | 是 | 拉伸高度 |  |
| polygon.polygonFeatures.FeatureStyle.bExtrude | string | 是 | 是否拉伸 |  |
| polygon.polygonFeatures.FeatureStyle.ploygonStyle | string | 是 | 外观样式 | 可选：Plane |

#### 添加WFS图层-线

```javascript
const entityObj = new App.WFS({
  "url": "http://172.31.10.107:18789/geoserver/ows", //支持本地绝对路径,本地相对路径,网络地址
  "type": "wfs",
  "zType": "z", //z: 数据中的z值+z; z+m 数据中的z值+m值+z; none,不使用数据中的高度,只用z;目前只支持面
  "z": 5000, //如果是矢量线,点数据,对每个点单独计算高度叠加
  "layerId": "gisAPI:hainan4",
  "geometryType": "line", //polygon, line, point
  "line": {
    "symbolField": "GBCODE",
    "symbolScheme": "EqualStr", //EqualStr, ContainStr, EqualNum, NumRange
    "lineFeatures": [
      {
        "symbolParams": "41020",
        "featureStyle": {
          "pixelSize": false, //是否以像素为单位定义线宽
          "lineColor": "ffdd5fff", //线的颜色
          "lineWidth": 50, //线宽(单位: 米)
          "lineStyle": "plane" //plane, cylinder,luminescent,arrow,arrow2
        }
      }
    ]
  }
});

// tip::: 向场景中添加实体
const res = await App.Scene.Add(entityObj);
console.log(res);

// tip::: 缓存全局对象,用于后续操作
cache.set('wfs', entityObj);
```

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数名** | **类型** | **必填** | **含义** | **备注** |
| url | string | 是 | 数据文件地址 | 支持http地址和本地绝对路径两种模式：  [http://http://200.10.99.220:8080/hainan4.geojson](http://http//200.10.99.220:8080/hainan4.geojson)  file:///D:/Data/hainan4.geojson |
| type | string | 是 | WFS | WFS固定值 |
| layerId | string | 是 | 图层ID | 服务端定义的图层ID |
| ztype | string | 是 | 高度取值方式 | z: 文件中的z值+z; z+m:文件中的z值+m值+z; none:不使用文件中的高度,只用z; |
| z | string | 是 | 默认的高度偏移 | 单位：m |
| geometryType | string | 是 | 矢量要素类型 | 枚举值包含：polygen 多边形；ponit 点；line 线 |
| line | object | 是 | 线样式设置 |  |
| line.random | bool | 是 | 是否使用随机颜色 | true：所有要素使用随机颜色；false：所有要素使用指定的颜色 |
| line.symbolField | string | 是 | 样式匹配所选择的要素属性 | 矢量数据中的属性字段key，可置空，置空时默认选择polygonFeatures中定义的第一组样式 |
| line.symbolScheme | string | 是 | 属性匹配方式 | EqualStr：字符串精确匹配, ContainStr字符串关键字匹配, EqualNum 数值精确匹配, NumRange数值范围匹配 |
| line.lineFeatures | array | 是 | 线样式列表 |  |
| line.lineFeatures.symbolParams | string | 是 | 此样式所匹配的值 | 当为数字范围时“100,200”，代表值在100-200之间的要素使用此样式 |
| line.lineFeatures.geoFeatureStyle | object | 是 | 线样式 |  |
| line.lineFeatures.geoFeatureStyle.PixelSize | bool | 是 | 是否采用像素单位 | 是否以像素为单位定义线的宽度，true时pointSize为像素，false时pointSize为米 |
| line.lineFeatures.geoFeatureStyle.lineColor | string | 是 | 线颜色 | HEXA颜色 |
| line.lineFeatures.geoFeatureStyle.lineWidth | string | 是 | 线的宽度 |  |
| line.lineFeatures.geoFeatureStyle.lineStyle | string | 是 | 线的外观样式 | 可选：Plane |

#### 添加WFS图层-点

```javascript
const entityObj = new App.WFS({
  "url": "http://172.31.10.107:18789/geoserver/ows", //支持本地绝对路径,本地相对路径,网络地址
  "type": "wfs",
  "zType": "z", //z: 数据中的z值+z; z+m 数据中的z值+m值+z; none,不使用数据中的高度,只用z;目前只支持面
  "z": 5000, //如果是矢量线,点数据,对每个点单独计算高度叠加
  "layerId": "gisAPI:hainan4",
  "geometryType": "point", //polygon, line, point
  "point": {
    "symbolField": "",
    "symbolScheme": "EqualNum", //EqualStr, ContainStr, EqualNum, NumRange
    "pointFeatures": [
      {
        "symbolParams": "",
        "featureStyle": {
          "pixelSize": false, //是否以像素为单位定义点的大小
          "pointColor": "f490ffff", //点的颜色
          "pointSize": 30000, //点的大小(单位: 米)
          "pointStyle": "circle", //circle, vertebral,needle,column,ripples
          "text": ["文字","29fea1ff","20"]
        }
      }
    ]
  }
});

// tip::: 向场景中添加实体
const res = await App.Scene.Add(entityObj);
console.log(res);

// tip::: 缓存全局对象,用于后续操作
cache.set('wfs', entityObj);
```

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数名** | **类型** | **必填** | **含义** | **备注** |
| url | string | 是 | WFS服务地址 | 目前不支持自签的https证书 |
| ztype | string | 是 | 高度取值方式 | z: 文件中的z值+z; z+m:文件中的z值+m值+z; none:不使用文件中的高度,只用z; |
| z | string | 是 | 默认的高度偏移 | 单位：m |
| geometryType | string | 是 | 矢量要素类型 | 枚举值包含：polygen 多边形；ponit 点；line 线 |
| point | object | 是 | 点样式设置 |  |
| point.random | bool | 是 | 是否使用随机颜色 | true：所有要素使用随机颜色；false：所有要素使用指定的颜色 |
| point.symbolField | string | 是 | 样式匹配所选择的要素属性 | 矢量数据中的属性字段key，可置空，置空时默认选择polygonFeatures中定义的第一组样式 |
| point.symbolScheme | string | 是 | 属性匹配方式 | EqualStr：字符串精确匹配, ContainStr字符串关键字匹配, EqualNum 数值精确匹配, NumRange数值范围匹配 |
| point.pointFeatures | array | 是 | 点样式列表 |  |
| point.pointFeatures.symbolParams | string | 是 | 此样式所匹配的值 | 当为数字范围时“100,200”，代表值在100-200之间的要素使用此样式 |
| point.pointFeatures.featureStyle | object | 是 | 点样式 |  |
| point.pointFeatures.featureStyle.PixelSize | bool | 是 | 是否采用像素单位 | 是否以像素为单位定义点大小，true时pointSize为像素，false时pointSize为米 |
| point.pointFeatures.featureStyle.pointColor | string | 是 | 点颜色 | HEXA颜色 |
| point.pointFeatures.featureStyle.pointSize | string | 是 | 点的尺寸 |  |
| point.pointFeatures.featureStyle.pointStyle | string | 是 | 点的外观样式 | 可选：Circle |
| point.pointFeatures.featureStyle.Text | array | 是 | 点上文字信息 | ["GDP, "ff0000ff", "30"] 三个元素分别代表文本内容关联到矢量数据的属性key，文字颜色以及文字大小 |

#### 更新图层样式-多边形

```javascript
const json = {
  "zType": "z", //z: 文件中的z值+z; z+m 文件中的z值+m值+z; none,不使用文件中的高度,只用z;目前只支持面
  "z": 5000, //如果是矢量线,点数据,需要对每个点单独计算高度叠加
  "geometryType": "polygon", //polygon, line, point
  "polygon": {
    "random": false,
    "symbolField": "GDP", //样式配置属性,置空时所有要素使用geoFeatureSymbolArray中的第一组样式
    "symbolScheme": "NumRange", //EqualStr, ContainStr, EqualNum, NumRange
    "polygonFeatures": [
      {
        "symbolParams": "200,400",
        "featureStyle": {
          "ploygonStyle": "block",
          "filledColor": "daffa5ff",
          "bOutline": true,
          "outlineColor": "ffd427ff",
          "outlineWidth": 1,
          "bExtrude": true,
          "extrudeHeight": 10000,
          "extrudeHeightField": "",
          "topColor": "befe86ff",
          "bottomColor": "ffe52fff",
          "sideColor": "705efeff",
          "bShowTop": true,
          "bShowBottom": true,
          "bShowSides": true
        }
      },
      {
        "symbolParams": "400,600",
        "featureStyle": {
          "ploygonStyle": "block",
          "filledColor": "ff9dd1ff",
          "bOutline": true,
          "outlineColor": "1fff9bff",
          "outlineWidth": 1,
          "bExtrude": true,
          "extrudeHeight": 6000,
          "extrudeHeightField": "",
          "topColor": "dd8cfeff",
          "bottomColor": "b8d3ffff",
          "bSideColor": "41fec6ff",
          "bShowTop": true,
          "bShowBottom": true,
          "bShowSides": true
        }
      },
      {
        "symbolParams": "600,800",
        "featureStyle": {
          "ploygonStyle": "block",
          "filledColor": "e96fffff",
          "bOutline": true,
          "outlineColor": "ffc7e8ff",
          "outlineWidth": 1,
          "bExtrude": true,
          "extrudeHeight": 8000,
          "extrudeHeightField": "",
          "topColor": "7e46ffff",
          "bottomColor": "ff07b8ff",
          "sideColor": "ffa347ff",
          "bShowTop": true,
          "bShowBottom": true,
          "bShowSides": true
        }
      }
    ]
  }
}

// tip::: 获取创建时缓存的对象
const object = cache.get('wfs');

const res = await object.UpdateLayerStyle(json);
```

#### 更新图层样式-线

```javascript
const json = {
  "zType": "z", //z: 文件中的z值+z; z+m 文件中的z值+m值+z; none,不使用文件中的高度,只用z;目前只支持面
  "z": 5000, //如果是矢量线,点数据,需要对每个点单独计算高度叠加
 "line": {
    "symbolField": "GBCODE",
    "symbolScheme": "EqualStr", //EqualStr, ContainStr, EqualNum, NumRange
    "lineFeatures": [
      {
        "symbolParams": "41020",
        "featureStyle": {
          "pixelSize": false, //是否以像素为单位定义线宽
          "lineColor": "ffdd5fff", //线的颜色
          "lineWidth": 50, //线宽(单位: 米)
          "lineStyle": "plane" //plane, cylinder,luminescent,arrow,arrow2
        }
      }
    ]
  }
}

// tip::: 获取创建时缓存的对象
const object = cache.get('wfs');
const res = await object.UpdateLayerStyle(json);
```

#### 更新图层样式-点

```javascript
const json = {
  "zType": "z", //z: 文件中的z值+z; z+m 文件中的z值+m值+z; none,不使用文件中的高度,只用z;目前只支持面
  "z": 5000, //如果是矢量线,点数据,需要对每个点单独计算高度叠加
  "geometryType": "point", //polygon, line, point
  "point": {
    "symbolField": "",
    "symbolScheme": "EqualNum", //EqualStr, ContainStr, EqualNum, NumRange
    "pointFeatures": [
      {
        "symbolParams": "",
        "featureStyle": {
          "pixelSize": false, //是否以像素为单位定义点的大小
          "pointColor": "f490ffff", //点的颜色
          "pointSize": 30000, //点的大小(单位: 米)
          "pointStyle": "circle", //circle, vertebral,needle,column,ripples
          "text": ["文字","29fea1ff","20"]
        }
      }
    ]
  }
}

// tip::: 获取创建时缓存的对象
const object = cache.get('wfs');
const res = await object.UpdateLayerStyle(json);
```

#### 显示/隐藏元素

```javascript
const json = {
  "fids": ["58", "61"], //元素id
  "bVisible": false //true: 显示; false: 隐藏
}

// tip::: 获取创建时缓存的对象
const object = cache.get('wfs');
const res = await object.SetFeatureVisible(json);
console.log(res);
```

#### 聚焦到元素

```javascript
const json = {
  "rotation": {
    "pitch": -60, //俯仰角;取值范围[-90~0]
    "yaw": 0, //偏航角;取值范围[-180~180](0:东; 90:南; -90:北)
    "roll": 0 //翻滚角;取值范围[-180~180]
  },
  "distanceFactor": 0.2, //视野参数范围[0.1~1]; 占满屏幕百分比
  "flyTime": 1, //过渡时长(单位:秒)
  "fids": ["58"] //元素id
};

// tip::: 获取创建时缓存的对象
const object = cache.get('wfs');
const res = await object.SetFeatureFocus(json);
console.log(res);
```

#### 高亮元素

```javascript
const json = {
  "fids": ["58", "61"], //元素id
  "bHighLight": true, //true: 高亮; false: 不高亮
  "color": "e9fe2bff", //颜色(HEXA颜色值)
}

// tip::: 获取创建时缓存的对象
const object = cache.get('wfs');
const res = await object.SetFeatureHighLight(json);
```

#### 设置图层偏移

图层,当模式为add时有效

```javascript
const json = [8000, 8000, 5000] //X,Y,Z轴偏移量(单位: cm)

// 获取创建时缓存的对象
const object = cache.get('wfs');

const res = await object.SetLayerOffset(json);
```

#### 设置图层旋转

设置图层旋转,当模式为add时有效

```javascript
const json = {
  "rotation": {
    "pitch": 0, //俯仰角;取值范围[-180~180]
    "yaw": 30, //偏航角;取值范围[-180~180]
    "roll": 0 //翻滚角;取值范围[-180~180]
  }
};

// 获取创建时缓存的对象
const object = cache.get('wfs');

const res = await object.SetLayerRotation(json);
```

### WCS（id: 870）

#### 创建WCS图层

```javascript
const entityObj = new App.AesRTWCS({
  "url": "http://172.31.10.43:8080/geoserver/ows",
  "coverage": "ne:hainan_mainland_mercator",
  "heads": {}, //[可选]
  "model": "add", //cover:覆盖地形贴图, add:贴花,height: 高程
  "tiffPresets": {
    "colorRamp": [  //颜色插值，单波段时有效
      "ff967dff",
      "6e85ffff",
      "4a0cffff",
      "ff5a08ff",
      "f47affff"
    ],
    "minValue": 0,  //归一化最小值
    "maxValue": 68,  //归一化最大值
  }
});

// 向场景中添加实体
const res = await App.Scene.Add(entityObj);
console.log(res);

// 缓存全局对象,用于后续操作
cache.set('wcs', entityObj);
```

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数名** | **类型** | **必填** | **含义** | **备注** |
| url | string | 是 | WCS服务地址 | 目前不支持自签的HTTPS证书 |
| coverage | string | 是 | 图层名称 | 图层名称，服务端定义 |
| heads | string | 否 | 请求头 | 可选参数 |
| model | string | 是 | 渲染模式 | cover: 覆盖地形贴图, add:平面渲染，height: 修改地形高程 |
| tiffPresets | object | 是 | 颜色插值预设 | 单位：m |
| tiffPresets.colorRamp | array | 是 | 插值色阶 | 目前只支持线性插值，单波段时有效 |
| minValue | string | 是 | 归一化最小值 |  |
| minValue | string | 是 | 归一化最大值 |  |

#### 设置图层偏移

图层,当模式为add时有效

```javascript
const json = [8000, 8000, 5000] //X,Y,Z轴偏移量(单位: cm)

// 获取创建时缓存的对象
const object = cache.get('wcs');

const res = await object.SetLayerOffset(json);
```

#### 设置图层旋转

设置图层旋转,当模式为add时有效

```javascript
const json = {
  "rotation": {
    "pitch": 0, //俯仰角;取值范围[-180~180]
    "yaw": 30, //偏航角;取值范围[-180~180]
    "roll": 0 //翻滚角;取值范围[-180~180]
  }
};

// 获取创建时缓存的对象
const object = cache.get('wcs');

const res = await object.SetLayerRotation(json);
```

#### 将图层置于最上层

将图层显示到最上方,当模式为cover时有效

```javascript
// 获取创建时缓存的对象
const object = cache.get('wcs');
const res = await object.SetLayerToTop();
```

## （高级版）栅格数据

### GeoTiff（id: 871）

#### 创建GeoTiff图层

```javascript
const entityObj = new App.AesRTTiff({
  "url": "http://47.108.200.15:8089/hainan_mainlan_mercator.tif",
  "style": "tiff", //[可选]
  "model": "cover", //cover:覆盖地形贴图, add:贴花, height: 高程
  "tiffPresets": {
    "colorRamp": [  //色阶
      "a56ffeff",
      "ff2bf4ff",
      "cab1ffff",
      "2cffb7ff",
      "06fefaff"
    ],
    "minValue": 0,   //归一化最小值
    "maxValue": 30,  //归一化最大值
  }
});

// tip::: 向场景中添加实体
const res = await App.Scene.Add(entityObj);
console.log(res);

// tip::: 缓存全局对象,用于后续操作
cache.set('tiff', entityObj);
```

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数名** | **类型** | **必填** | **含义** | **备注** |
| url | string | 是 | WCS服务地址 | 目前不支持自签的HTTPS证书 |
| coverage | string | 是 | 图层名称 | 图层名称，服务端定义 |
| heads | string | 否 | 请求头 | 可选参数 |
| model | string | 是 | 渲染模式 | cover: 覆盖地形贴图, add:平面渲染，height: 修改地形高程 |
| tiffPresets | object | 是 | 颜色插值预设 | 单位：m |
| tiffPresets.colorRamp | array | 是 | 插值色阶 | 目前只支持线性插值，单波段时有效 |
| minValue | string | 是 | 归一化最小值 |  |
| minValue | string | 是 | 归一化最大值 |  |

#### 显示/隐藏图层

```javascript
const object = cache.get('tiff');

const res = await object.SetLayerVisible(false);

//true: 显示; false: 隐藏
```

#### 聚焦到图层

```javascript
const json = {
  "rotation": {
    "pitch": -60, //俯仰角;取值范围[-90~0]
    "yaw": 0, //偏航角;取值范围[-180~180](0:东; 90:南; -90:北)
    "roll": 0 //翻滚角;取值范围[-180~180]
  },
  "distanceFactor": 0.2, //视野参数范围[0.1~1]; 占满屏幕百分比
  "flyTime": 1 //过渡时长(单位:秒)
};

// 获取创建时缓存的对象
const object = cache.get('tiff');

const res = await object.SetLayerFocus(json);
```

#### 设置图层偏移

图层,当模式为add时有效

```javascript
const json = [8000, 8000, 5000] //X,Y,Z轴偏移量(单位: cm)

// 获取创建时缓存的对象
const object = cache.get('tiff');

const res = await object.SetLayerOffset(json);
```

#### 设置图层旋转

```javascript
const json = {
  "rotation": {
    "pitch": 0, //俯仰角;取值范围[-180~180]
    "yaw": 30, //偏航角;取值范围[-180~180]
    "roll": 0 //翻滚角;取值范围[-180~180]
  }
};

// 获取创建时缓存的对象
const object = cache.get('tiff');

const res = await object.SetLayerRotation(json);
```

#### 将图层置于最上层

将图层显示到最上方,当模式为cover时有效

```javascript
// 获取创建时缓存的对象
const object = cache.get('tiff');

const res = await object.SetLayerToTop();
```

#### 获取图层信息

```javascript
// 获取创建时缓存的对象
const object = cache.get('tiff');

const res = await object.GetLayerInfo();
```

#### 删除图层

```javascript
// 获取创建时缓存的对象
const object = cache.get('tiff');

const res = await object.Delete();
```

## （高级版）三维空间数据

### 3Dtiles（id: 872）

#### 创建3Dtiles图层

```javascript
const entityObj = new App.TilesLayer({
  "url": "file:///D:/IBG/3DTiles/3DTiles/HNWN/3dt_Aes/tileset.json",
  "heads": {}, //[可选]
  "bActive": true, //color是否生效
  "color": "ff23c9ff",
});

// tip::: 向场景中添加实体
const res = await App.Scene.Add(entityObj);
console.log(res);

// tip::: 缓存全局对象,用于后续操作
cache.set('tiles', entityObj);
```

#### 显示/隐藏图层

```javascript
const object = cache.get('tiles');

const res = await object.SetLayerVisible(false);

//true: 显示; false: 隐藏
```

#### 聚焦到图层

```javascript
const json = {
  "rotation": {
    "pitch": -60, //俯仰角;取值范围[-90~0]
    "yaw": 0, //偏航角;取值范围[-180~180](0:东; 90:南; -90:北)
    "roll": 0 //翻滚角;取值范围[-180~180]
  },
  "distanceFactor": 0.2, //视野参数范围[0.1~1]; 占满屏幕百分比
  "flyTime": 1 //过渡时长(单位:秒)
};

// tip::: 获取创建时缓存的对象
const object = cache.get('tiles');

const res = await object.SetLayerFocus(json);
```

#### 设置图层偏移

```javascript
const json = [8000, 8000, 5000] //X,Y,Z轴偏移量(单位: cm)

// 获取创建时缓存的对象
const object = cache.get('tiles');

const res = await object.SetLayerOffset(json);
```

#### 设置图层旋转

```javascript
const json = {
  "rotation": {
    "pitch": 0, //俯仰角;取值范围[-180~180]
    "yaw": 30, //偏航角;取值范围[-180~180]
    "roll": 0 //翻滚角;取值范围[-180~180]
  }
};

// 获取创建时缓存的对象
const object = cache.get('tiles');

const res = await object.SetLayerRotation(json);
```

#### 获取图层信息

```javascript
// tip::: 获取创建时缓存的对象
const object = cache.get('tiles');

const res = await object.GetLayerInfo();
```

#### 删除图层

```javascript
// tip::: 获取创建时缓存的对象
const object = cache.get('tiles');

const res = await object.Delete();
```

## 基础版（免费版）

### 初始化（id: 873）

#### 初始化AesRT Api

```javascript
const res = await App.aesrt.InitFree();

console.log(res);
```

#### 获取AesRT Api版本

```javascript
const res = await App.aesrt.GetVersionFree();

console.log(res);
```

#### 切换坐标系

```javascript
const res = await App.aesrt.UpdateProjectionFree();

console.log(res);
```

### 矢量SHP（id: 874）

#### 创建矢量SHP图层

```javascript
const entityObj = new App.VectorFree({
  "url": "file:///D:/IBG/RTData/Shps/hainan4.shp", //支持本地绝对路径,本地相对路径,网络地址
  "type": "shp",
  "zType": "z", //z: 文件中的z值+z; z+m 文件中的z值+m值+z; none,不使用文件中的高度,只用z;目前只支持面
  "z": 1000, //如果是矢量线,点数据,需要对每个点单独计算高度叠加
  "geometryType": "polygon", //polygon, line, point
  "polygon": {
    "random": false,
    "symbolField": "GDP", //样式配置属性,置空时所有要素使用geoFeatureSymbolArray中的第一组样式
    "symbolScheme": "NumRange", //EqualStr, ContainStr, EqualNum, NumRange
    "polygonFeatures": [
      {
        "symbolParams": "0,200",
        "featureStyle": {
          "ploygonStyle": "block", //类型: box, stripe
          "filledColor": "ffaadeff", //多边形填充颜色
          "bOutline": true, //是否显示轮廓
          "outlineColor": "ff5d51ff", //轮廓颜色
          "outlineWidth": 1, //轮廓宽度
          "bExtrude": true, //是否拉伸
          "extrudeHeight": 9500, //图层整体拉伸高度
          "extrudeHeightField": "",
          "topColor": "ffde47ff",
          "bottomColor": "f4ff07ff",
          "sideColor": "6a4dfeff",
          "bShowTop": true,
          "bShowBottom": true,
          "bShowSides": true
        }
      },
      {
        "symbolParams": "200,400",
        "featureStyle": {
          "ploygonStyle": "block",
          "filledColor": "ffb68dff",
          "bOutline": true,
          "outlineColor": "4c33ffff",
          "outlineWidth": 1,
          "bExtrude": true,
          "extrudeHeight": 6500,
          "extrudeHeightField": "",
          "topColor": "442bffff",
          "bottomColor": "ffa9f3ff",
          "sideColor": "ffaf97ff",
          "bShowTop": true,
          "bShowBottom": true,
          "bShowSides": true
        }
      },
      {
        "symbolParams": "400,600",
        "featureStyle": {
          "ploygonStyle": "block",
          "filledColor": "8627ffff",
          "bOutline": true,
          "outlineColor": "903fffff",
          "outlineWidth": 1,
          "bExtrude": true,
          "extrudeHeight": 6500,
          "extrudeHeightField": "",
          "topColor": "dfabffff",
          "bottomColor": "1aff82ff",
          "sideColor": "2aff96ff",
          "bShowTop": true,
          "bShowBottom": true,
          "bShowSides": true
        }
      },
      {
        "symbolParams": "600,800",
        "featureStyle": {
          "ploygonStyle": "block",
          "filledColor": "ff250cff",
          "bOutline": true,
          "outlineColor": "82ff44ff",
          "outlineWidth": 1,
          "bExtrude": true,
          "extrudeHeight": 3500,
          "extrudeHeightField": "",
          "topColor": "3ddcffff",
          "bottomColor": "1e93ffff",
          "sideColor": "4eff57ff",
          "bShowTop": true,
          "bShowBottom": true,
          "bShowSides": true
        }
      },
      {
        "symbolParams": "800,1000",
        "featureStyle": {
          "ploygonStyle": "block",
          "filledColor": "deff16ff",
          "bOutline": true,
          "outlineColor": "c9ffe1ff",
          "outlineWidth": 1,
          "bExtrude": true,
          "extrudeHeight": 8500,
          "extrudeHeightField": "",
          "topColor": "d6ff32ff",
          "bottomColor": "ff6104ff",
          "sideColor": "6efffcff",
          "bShowTop": true,
          "bShowBottom": true,
          "bShowSides": true
        }
      }
    ]
  }
});

// tip::: 向场景中添加实体
const res = await App.Scene.Add(entityObj);
console.log(res);

// tip::: 缓存全局对象,用于后续操作
cache.set('vector', entityObj);
```

#### 高亮元素

```javascript
const json = {
  "fids": ["58", "61"], //元素id
  "bHighLight": true, //true: 高亮; false: 不高亮
  "color": "12fdffff", //颜色(HEXA颜色值)
}

// tip::: 获取创建时缓存的对象
const object = cache.get('vector');

const res = await object.SetFeatureHighLight(json);

console.log(res);
```

#### 设置元素点击行为

```javascript
App.aesrt.SetLayerClickFree("Feature", (res) => {
  console.log(res);
});

// Feature 元素可点击
// Layer 图层可点击
// None 任何元素不可点击
```

#### 删除实体

```javascript

const object = cache.get('vector');

const res = await object.Delete();

console.log(res);
```

### OGC服务（id: 875）

#### 创建WMS图层

```javascript
const entityObj = new App.AesRTWMSFree({
  "url": "http://172.31.10.107:18789/geoserver/ows",
  "heads": {}, //[可选]
  "layerId": "gisAPI:hainan_mainland",
  "crs": "EPSG:900913",
  "style": "" //[可选]
});

// tip::: 向场景中添加实体
const res = await App.Scene.Add(entityObj);
console.log(res);

// tip::: 缓存全局对象,用于后续操作
cache.set('wms', entityObj);
```

#### 设置图层偏移

```javascript
const json = [8000, 8000, 5000] //X,Y,Z轴偏移量(单位: m)

// 获取创建时缓存的对象
const object = cache.get('wms');

const res = await object.SetLayerOffset(json);
```

#### 设置图层旋转

```javascript
const json = {
  "rotation": {
    "pitch": 0, //俯仰角;取值范围[-180~180]
    "yaw": 30, //偏航角;取值范围[-180~180]
    "roll": 0 //翻滚角;取值范围[-180~180]
  }
};

// 获取创建时缓存的对象
const object = cache.get('wms');

const res = await object.SetLayerRotation(json);
```

#### 删除实体

```javascript

const object = cache.get('wms');

const res = await object.Delete();

console.log(res);
```

### GeoTiff（id: 876）

#### 创建GeoTiff图层

```javascript
const entityObj = new App.AesRTTiffFree({
  "url": "file:///D:/IBG/RTData/GeoTIFF/World_Mercator.tif",
  "tiffPresets": {
    "colorRamp": [
      "ff67acff",
      "e3deffff",
      "03fdffff",
      "217cffff",
      "fed4acff"
    ],
    "minValue": 0,
    "maxValue": 30,
  }
});

// tip::: 向场景中添加实体
const res = await App.Scene.Add(entityObj);
console.log(res);

// tip::: 缓存全局对象,用于后续操作
cache.set('tiff', entityObj);
```

#### 设置图层偏移

```javascript
const json = [8000, 8000, 5000] //X,Y,Z轴偏移量(单位: cm)

// 获取创建时缓存的对象
const object = cache.get('tiff');

const res = await object.SetLayerOffset(json);
```

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数名** | **类型** | **必填** | **含义** | **备注** |
| url | string | 是 | 图片地址 | 目前不支持自签的HTTPS证书 |
| tiffPresets | object | 是 | 颜色插值预设 | 单位：m |
| tiffPresets.colorRamp | array | 是 | 插值色阶 | 目前只支持线性插值 |
| minValue | string | 是 | 归一化最小值 |  |
| minValue | string | 是 | 归一化最大值 |  |

#### 设置图层旋转

```javascript
const json = {
  "rotation": {
    "pitch": 0, //俯仰角;取值范围[-180~180]
    "yaw": 30, //偏航角;取值范围[-180~180]
    "roll": 0 //翻滚角;取值范围[-180~180]
  }
};

// 获取创建时缓存的对象
const object = cache.get('tiff');

const res = await object.SetLayerRotation(json);
```

#### 删除实体

```javascript

const object = cache.get('tiff');

const res = await object.Delete();

console.log(res);
```

### 3DTiles（id: 877）

#### 创建3DTiles图层

```javascript
const entityObj = new App.TilesFree({
  "url": "file:///D:/IBG/3DTiles/3DTiles/HNWN/3dt_Aes/tileset.json",
  "heads": {}, //[可选]
  "color": "fead6eff",
});

// tip::: 向场景中添加实体
const res = await App.Scene.Add(entityObj);
console.log(res);

// tip::: 缓存全局对象,用于后续操作
cache.set('tiles', entityObj);
```

#### 删除实体

```javascript

const object = cache.get('tiles');

const res = await object.Delete();

console.log(res);
```
