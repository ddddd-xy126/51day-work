# CIM API 2.3.0

> 来源：https://wdpapidoc.51aes.com/apifunc/wdpapi （typeId=4, versionId=136），抓取于 2026-10-27

## 安装部署

### SDK安装（id: 1961）

#### SDK安装

1.安装 CIM API SDK

```javascript
npm install wdpapi
npm install @wdp-api/cim-api
```

2.工程中引入cimApi

```javascript
import WdpApi from "wdpapi";
import CimApi from "@wdp-api/cim-api";
```

3.初始化插件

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

// 安装CimApi插件到wdpapi对象
const res = await App.Plugin.Install(CimApi);
console.log(res.result.id)

// 插件卸载
await App.Plugin.Uninstall(res.result.id);
```

获取版本信息

```javascript
const res = await App.cim.GetVersion();
console.log(res);

{
    "success": true,
    "message": "",
    "result": {
        "CimApiJsSdk": "1.1.0",
        "CimApiScenePlugins": "1.1.0"
    }
}
```

### 版本发布日志（id: 2885）

#### 版本发布日志

CIM API SDK v2.3.0

**发布日期**：2026-09-03

**发布类型**：功能版本

本版本新增交通仿真与三维空间网格能力，将原TIMAPI中的实时交通数据接入、交通设施可视化、信号控制、车辆交互和空间数据表达等业务能力进行了进一步的标准化、丰富和迁移，同时删除了原TIMAPI中若干需要特殊定制的接口。所有新增实体均接入 CIM API SDK 统一的创建、更新、查询与删除机制，可按照标准实体生命周期进行管理。

#### **新增功能**

1. **实时车流与车辆管理**
2. 新增 App.TrafficFlow，支持实时车流数据源接入、更新和运行状态控制。
3. 支持车辆信息查询、关注车辆管理、车辆数据记录、气泡与速度框显隐控制。
4. 支持设置车辆告警围界，并提供围界告警事件回调。
5. **实时人流与热力图**
6. 新增 App.HumanFlow，支持实时人流数据接入、楼层筛选及人员效果显隐。
7. 支持配置热力图范围、颜色梯度和密度区间。
8. **交通相机与车辆巡航**
9. 新增 App.TrafficCamAPI，支持按车辆 ID 跟随、点击车辆跟随和退出车辆相机。
10. 支持加载、启动和更新车辆相机巡航任务。
11. 新增车辆相机状态变化回调。
12. **交通流量与路网分析**
13. 新增 App.TrafficSectionFlow，支持道路截面流量统计及统计结果查询。
14. 新增 App.TrafficOdRoad，支持加载、更新和删除 OD 高精路网。
15. 新增 App.TrafficFlowBoundary 兼容对象，用于维护车流围界配置。
16. **交通信号控制**
17. 新增 App.TIMSignalEntity，支持批量创建、更新和删除交通信号线实体。
18. 新增 App.TIMSignalController，支持连接实时信号控制数据源。
19. **交通设备与事件可视化**
20. 新增 App.TIMRadar 雷达扫描效果。
21. 新增 App.TIMMiwave 微波检测视场。
22. 新增 App.TIMCamera 摄像机设备视锥。
23. 新增 App.TIMEvent 交通事件标记，支持 11 类交通事件。
24. **三维空间网格**
25. 新增 App.SpatialGrid，支持创建、更新、显隐和删除三维规则网格。
26. 支持通过 location、GridSize 和 GridNumber 配置网格位置、尺寸与三轴数量。
27. 支持通过 App.Scene.Add(entity, operations) 设置表面、地面或海拔高度参考。
28. **风场模拟**
29. 新增 App.WindField，支持创建、更新、查询和删除风场实体。
30. 支持配置风场范围、风速、风向、颜色梯度和风速映射区间。
31. 支持风场实体聚焦和表面、地面或海拔贴合。
32. **测量工具**
33. 新增 App.cim.MeasureTool，提供统一的测量启动和结束接口。
34. 支持距离、面积、体积、高度、空间高度、表面、角度和分段距离测量。
35. 支持通过 App.cim.MeasureTool.End() 结束当前测量状态。
36. **第一人称和第三人称漫游**
37. 新增 App.cim.Roam，提供漫游模式的启动和结束接口。
38. 支持通过 App.cim.Roam.Start({ pawnType: 'FPS' }) 进入第一人称漫游，通过 pawnType: 'TPS' 进入第三人称漫游。
39. 支持通过 App.cim.Roam.End() 结束漫游并返回默认视角。

## 通用行为

### 通用行为（id: 1963）

#### 获取属性

```javascript
async function GetInfo () {
  // 示例：获取高线分析对象信息
  // entityObj 为 new App.ContourAnalysis({...}) 时创建的对象;

  const res = await entityObj.Get();
  console.log(res)

}
```

#### 删除实体

```javascript
async function Delete () {

  // 示例：删除 高线分析实体 ContourAnalysis
  // entityObj 为 new App.ContourAnalysis({...}) 时创建的对象;
  await entityObj.Delete();

}
```

### 镜头漫游（id: 2887）

#### 镜头漫游

通过键鼠操作镜头进行第1/3人称漫游

```javascript
// 第一人称
await App.cim.Roam.Start({ pawnType: 'FPS' });

// 第三人称
await App.cim.Roam.Start({ pawnType: 'TPS' });

// 结束漫游并返回默认视角
await App.cim.Roam.End();
```

[{"id":657,"name":"屏幕截图 2026-06-25 144453","url":"/profile/upload/2026/06/25/屏幕截图 2026-06-25 144453\_20260625144954A053.png","type":2,"raw":{"id":657,"fileName":"屏幕截图 2026-06-25 144453.png","path":"/profile/upload/2026/06/25/屏幕截图 2026-06-25 144453\_20260625144954A053.png","type":2,"used":0,"usedLocation":"通用行为 -> 镜头漫游","deleted":0,"createdAt":"2026-06-25T14:49:55","createdBy":"admin","updatedAt":"2026-06-25T14:49:55","updatedBy":"admin"}}]

## 空间分析

### 开敞度分析（id: 1964）

#### 开敞度分析

创建开敞度分析对象。

const entityObj = new App.OpennessAnalysis({

"coord": "121.49704709,31.23592140,32", //坐标

"coordZ": 0, //高度,单位m

"coordZType": 0, //坐标高度类型(0:相对3D世界表面;1:相对3D世界地面;2: 相对3D世界海拔;坐标高度类型(0:相对3D世界表面;1:相对3D世界地面;2: 相对3D世界海拔;

"radius": 300, //观察半径(单位:米)

"startAngle": 0, //起始角度

"endAngle": 360, //终止角度

"visibleColor": "ae7eff", //可视部分颜色

"hiddenColor": "16cdff", //隐藏部分颜色

"showType": 0, //显示类型(0:全部显示;1:可视部分;2:隐藏部分)

"close": false //是否封口

});

const res = await App.Scene.Add(entityObj);

|  |  |  |  |
| --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** |
| coord | string | ✅ | 坐标点 lng,lat |
| coordZ | integer | ✅ | 高度(单位:米) |
| coordZType | integer | ✅ | 坐标高度类型(0:相对3D世界表面;1:相对3D世界地面;2: 相对3D世界海拔; 注:cad坐标无效) |
| radius | integer | ✅ | 观察半径(单位:米) |
| startAngle | integer | ✅ | 起始角度(0~360) |
| endAngle | integer | ✅ | 终止角度(0~360) |
| visibleColor | string | ✅ | 可视部分颜色 |
| hiddenColor | string | ✅ | 隐藏部分颜色 |
| showType | integer | ✅ | 显示类型(0:全部显示;1:可视部分;2:隐藏部分) |
| close | boolean | ✅ | 是否封口 |

[{"id":625,"name":"开敞度","url":"/profile/upload/2026/02/08/开敞度\_20260208202131A021.webp","type":2,"raw":{"id":625,"fileName":"开敞度.webp","path":"/profile/upload/2026/02/08/开敞度\_20260208202131A021.webp","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-02-08T20:21:32","createdBy":"admin","updatedAt":"2026-02-08T20:21:32","updatedBy":"admin"}}]

#### 成员函数

#### Update(object)

更新分析结果

const jsondata = {

"radius": 300,

"startAngle": 0,

"endAngle": 360,

"visibleColor": "7392ff",

"hiddenColor": "ff8e1e",

"showType": 0,

"close": false

}

await cache.get('openness').Update(jsondata)

参数说明：

|  |  |  |  |
| --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** |
| xFOV | integer | ✅ | 可视域水平视角范围(0~150) |
| yFOV | integer | ✅ | 可视域垂直视角范围(0~150) |
| radius | integer | ✅ | 半径(单位:米) |
| pitch | integer | ✅ | 可视域俯仰角(-90~90) |
| yaw | integer | ✅ | 可视域偏航角(0桭Ԙ, 0~360) |
| visibleColor | string | ✅ | 可视颜色 |
| hiddenColor | string | ✅ | 隐藏颜色 |

### 限高分析（id: 1965）

#### 限高分析

#### 创建限高分析对象。

const entityObj = new App.HeightLimitAnalysis({

"heightLimit": 1500,

"limitColor": "ffefc9",

"points": [

"121.49864712620499,31.256147270743853",

"121.48883000916418,31.251089484058205",

"121.49043985828526,31.243971677466156",

"121.50305603093527,31.246380131108076"

],

"isAllRegion": true

});

const res = await App.Scene.Add(entityObj);

参数说明

|  |  |  |  |
| --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** |
| heightLimit | string | ✅ | 限制高度(单位:米) |
| limitColor | string | ✅ | 限高效果颜色，支持十进制颜色值 |
| isAllRegion | boolean | ✅ | 是否使用全域检测，true:全域 false:固定范围 |
| points | [string] | ✅ | 检测范围(仅在使用范围检测时有效) |

[{"id":619,"name":"限高","url":"/profile/upload/2026/02/08/限高\_20260208202129A015.webp","type":2,"raw":{"id":619,"fileName":"限高.webp","path":"/profile/upload/2026/02/08/限高\_20260208202129A015.webp","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-02-08T20:21:29","createdBy":"admin","updatedAt":"2026-02-08T20:21:29","updatedBy":"admin"}}]

#### 成员函数

#### Update(object)

用途：更新分析结果。

```javascript
 const jsondata = {
      // 更新样式[可选]
      "heightLimit": 10,
      "limitColor": "ff4a8b",

      // 更新区域[可选]
      "isAllRegion": true,
      "points": ["121.50094189,31.24658765,26"],
}

await cache.get('heightlimit').Update(jsondata);
```

#### 参数说明：

|  |  |  |  |
| --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** |
| heightLimit | string | ✅ | 限制高度(单位:米) |
| limitColor | string | ✅ | 限高效果颜色，支持十W进制颜色值 |

### 通视分析（id: 1966）

#### 通视分析

创建通视分析对象。

const entityObj = new App.IntervisibleAnalysis({

"startCoords": ["121.49931942,31.25302133,32"],

"endCoords": ["121.51419652,31.23725071,55"],

"visibleColor": "fe6668",

"hiddenColor": "84ffa0"

});

const res = await App.Scene.Add(entityObj);

参数说明

|  |  |  |  |
| --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** |
| startCoords | string | ✅ | 观察点坐标值，,xy为经纬度，z为高度单位为米 |
| endCoords | [string] | ✅ | 目标点坐标集(支持不桬一个目标点) |
| visibleColor | string | ✅ | 可视部分颜色 |
| hiddenColor | string | ✅ | 遮挡部分颜色 |

[{"id":632,"name":"通视","url":"/profile/upload/2026/02/08/通视\_20260208202133A028.webp","type":2,"raw":{"id":632,"fileName":"通视.webp","path":"/profile/upload/2026/02/08/通视\_20260208202133A028.webp","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-02-08T20:21:33","createdBy":"admin","updatedAt":"2026-02-08T20:21:33","updatedBy":"admin"}}]

#### 成员函数

#### Update(object)

用途：更新分析结果。

const jsondata = {

"visibleColor": "feea4a",

"hiddenColor": "1bfe17"

}

await cache.get('intervisible').Update(jsondata);

参数说明：

|  |  |  |  |
| --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** |
| visibleColor | string | ✅ | 可视部分颜色 |
| hiddenColor | string | ✅ | 遮挡部分颜色 |

### 天际线分析（id: 1967）

#### 天际线分析

创建天际线分析对象。

const entityObj = new App.SkyLineAnalysis({

"color": "27ff3e",

"thickness": 15,

"outputWidth": "1920",

"outputHeigt": "1080",

"outputImageFileName": "",

});

const res = await App.Scene.Add(entityObj);

参数说明

|  |  |  |  |
| --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** |
| color | string | ✅ | 颜色 |
| thickness | integer | ✅ | 天际线线条粗细 |
| outputWidth | integer | ✅ | 输出图片宽度，output\_filename非空生效 |
| outputHeight | integer | ✅ | 输出图片高度，output\_filename非空生效 |
| outputFileName | string | ✅ | 输出图片文件完整名称(支持png, jpg)，如果非空，则输出截图 |

[{"id":608,"name":"天际线","url":"/profile/upload/2026/02/08/天际线\_20260208202120A004.webp","type":2,"raw":{"id":608,"fileName":"天际线.webp","path":"/profile/upload/2026/02/08/天际线\_20260208202120A004.webp","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-02-08T20:21:21","createdBy":"admin","updatedAt":"2026-02-08T20:21:21","updatedBy":"admin"}}]

#### 成员函数

#### Update(object)

用途：更新分析结果。

const jsondata = {

"color": "ff3788",

"thickness": 100

}

await cache.get('skyline').Update(jsondata);

参数说明：

|  |  |  |  |
| --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** |
| color | string | ✅ | 颜色 |
| thickness | integer | ✅ | 天际线线条粗细 |

### 等高线分析（id: 1968）

#### 等高线分析

创建等高线分析对象.

const entityObj = new App.ContourAnalysis({

"coord": "121.50868189,31.23486569,16",

"coordZ": 0,

"coordZType": 0,

"sizeX": 2100,

"sizeY": 2100,

"minHeight": 0,

"maxHeight": 100,

"interval": 5,

"type": 1,

"lineColor": "ffcb35",

"surfaceColors": ["00009CFF","007633FF","917200FF","C00000FF","FFFFE9FF"]

});

const res = await App.Scene.Add(entityObj);

#### 参数说明

|  |  |  |  |
| --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** |
| coord | string | ✅ | 中心坐标经纬度 |
| coordZ | integer | ✅ | 中心坐标高度 |
| coordZType | integer | ✅ | 坐标高度类型(0:相对3D世界表面,1:相对3D世界地面,2:相对3D世界海拔)注:CAD坐标无效 |
| sizeX | integer | ✅ | 东西方向的长度(单位:米) |
| sizeY | integer | ✅ | 南北方向的长度(单位:米) |
| minHeight | integer | ✅ | 高程归一化最小高度(单位:cm) |
| maxHeight | integer | ✅ | 高程归一化最大高度(单位:cm) |
| interval | integer | ✅ | 等高线间隔(单位:米) |
| type | integer | ✅ | 等高线类型( 1:只显示等高线 2:只显示等高面 3:№时显示等高线面) |
| lineColor | string | 否 | 等高线颜色(支持十W进制颜色代码,参数不设置时使用默认等高线颜色) |
| surfaceColors | [string] | ✅ | 面颜色数组(最大限制5个,参数不设置时使用默认5种等高线颜色) |

[{"id":623,"name":"等高线","url":"/profile/upload/2026/02/08/等高线\_20260208202131A019.png","type":2,"raw":{"id":623,"fileName":"等高线.png","path":"/profile/upload/2026/02/08/等高线\_20260208202131A019.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-02-08T20:21:31","createdBy":"admin","updatedAt":"2026-02-08T20:21:31","updatedBy":"admin"}}]

### 日照分析（id: 1969）

#### 日照分析

创建日照分析对象.

const entityObj = new App.SunLightAnalysis({

"coordinates": [

[121.47243551, 31.22135755, 39],

[121.49274509, 31.22718139, 42],

[121.46511916, 31.22184437, 55],

[121.49234913, 31.23381847, 18],

[121.47021573, 31.21914543, 24],

[121.46516786, 31.2355321, 48]

],

"height": 400,

"startDateTime": "2023.12.13-09.00.00",

"endDateTime": "2023.12.13-18.00.00",

"timeZone": 8,

"isDaylightSavingTime": false

});

const res = await App.Scene.Add(entityObj);

#### 参数说明

|  |  |  |  |
| --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** |
| coordinates | array | ✅ | 分析区域坐标集合 |
| height | integer | ✅ | 限高分析高度 |
| startDateTime | string | ✅ | 限高分析开始时间 |
| endDateTime | string | ✅ | 限高分析结束时间 |
| timeZone | integer | ✅ | 时区 |
| isDaylightSavingTime | boolean | ✅ | 是否为夏令时 |

[{"id":613,"name":"日照","url":"/profile/upload/2026/02/08/日照\_20260208202125A009.webp","type":2,"raw":{"id":613,"fileName":"日照.webp","path":"/profile/upload/2026/02/08/日照\_20260208202125A009.webp","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-02-08T20:21:26","createdBy":"admin","updatedAt":"2026-02-08T20:21:26","updatedBy":"admin"}}]

### 填挖方分析（id: 1970）

#### 填挖方分析

创建填挖方分析对象.

const entityObj = new App.DigTerrainAnalysis({

"coordinates": [

[121.47243551, 31.22135755, 39],

[121.49274509, 31.22718139, 42],

[121.46511916, 31.22184437, 55],

[121.49234913, 31.23381847, 18]

],

"depth": 200 //深度(单位:米)

});

const res = await App.Scene.Add(entityObj);

#### 参数说明

|  |  |  |  |
| --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** |
| coordinates | array | ✅ | 挖方区域 |
| depth | integer | ✅ | 挖方深度(单位:米) |

[{"id":617,"name":"填挖方","url":"/profile/upload/2026/02/08/填挖方\_20260208202127A013.webp","type":2,"raw":{"id":617,"fileName":"填挖方.webp","path":"/profile/upload/2026/02/08/填挖方\_20260208202127A013.webp","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-02-08T20:21:28","createdBy":"admin","updatedAt":"2026-02-08T20:21:28","updatedBy":"admin"}}]

### 风场模拟（id: 1986）

#### 风场模拟

微观局部的风场模拟特效，模拟风向，风速，绕流等现象

```javascript
const wind = new App.WindField({
  entityName: 'myName1',
  customId: 'my-heatmap-id',
  customData: { data: 'myCustomData' },
  location: [114.0254218492022, 22.547208976931824, 18.256940267753663],
  Bounds: [200, 200, 20],
  WindSpeed: 10,
  WindDirection: 45,
  gradientSetting: ['3319ff', '50ff7a', '2dff09', '9e14ff', 'ff00da'],
  WindSpeedRange: [0, 50],
});

await App.Scene.Add(wind,{
  calculateCoordZ: { coordZRef: 'surface', coordZOffset: 10 },
});
```

### 参数说明

|  |  |  |  |
| --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** |
| location | array | ✅ | 风场区域中心点位置 |
| Bounds | array | ✅ | 风场范围，长宽高 |
| WindSpeed | number | ✅ | 风速 |
| WindDirection | number | ✅ | 风向，正东为0度，顺时针 |
| gradientSetting | array | ✅ | 色卡设置 |
| WindSpeedRange | array | ✅ | 色卡插值风速范围 |

[{"id":648,"name":"企业微信截图\_17816675385018","url":"/profile/upload/2026/06/25/企业微信截图\_17816675385018\_20260625141426A044.png","type":2,"raw":{"id":648,"fileName":"企业微信截图\_17816675385018.png","path":"/profile/upload/2026/06/25/企业微信截图\_17816675385018\_20260625141426A044.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-06-25T14:14:26","createdBy":"admin","updatedAt":"2026-06-25T14:14:26","updatedBy":"admin"}}]

### 衍生方法

```javascript
await wind.Update({ WindSpeed: 25 });            // 更新
console.log(await wind.Get());                   // 获取
await wind.SetFocus();                           // 聚焦
await wind.SetFocus({                            // 聚焦
  distanceFactor: 0.6,
  flyTime: 1.0,
  rotation: { pitch: -45, yaw: 30 },
});
await wind.SnapTo({ type: 'surface', offset: 0 }); // 贴地
await wind.Delete();       //删除
```

### 多维测量工具（id: 1987）

#### 多维测量工具

多维度测量工具，支持距离、分段距离、面积、表面积、体积、高度、空间高度、角度测量

```javascript
/*创建测量工具*/
await App.cim.MeasureTool.Start({ type: 'Distance' });
// type 可选值：
// 'Distance'        距离
// 'SegmentDistance' 分段距离
// 'Area'            面积
// 'Surface'         表面积
// 'Volume'          体积
// 'Height'          高度
// 'SpatialHeight'   空间高度
// 'Angle'           角度


/*结束或清除测量线*/
await App.cim.MeasureTool.Start({ type: 'Distance' });
```

[{"id":656,"url":"/profile/upload/2026/06/25/屏幕截图 2026-06-25 144053\_20260625144952A052.png","name":"SegmentDistance","type":2,"raw":{"id":656,"fileName":"屏幕截图 2026-06-25 144053.png","path":"/profile/upload/2026/06/25/屏幕截图 2026-06-25 144053\_20260625144952A052.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-06-25T14:49:53","createdBy":"admin","updatedAt":"2026-06-25T14:49:53","updatedBy":"admin"}},{"id":655,"url":"/profile/upload/2026/06/25/屏幕截图 2026-06-25 144002\_20260625144950A051.png","name":"Angle","type":2,"raw":{"id":655,"fileName":"屏幕截图 2026-06-25 144002.png","path":"/profile/upload/2026/06/25/屏幕截图 2026-06-25 144002\_20260625144950A051.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-06-25T14:49:51","createdBy":"admin","updatedAt":"2026-06-25T14:49:51","updatedBy":"admin"}},{"id":654,"url":"/profile/upload/2026/06/25/屏幕截图 2026-06-25 143912\_20260625144948A050.png","name":"Surface","type":2,"raw":{"id":654,"fileName":"屏幕截图 2026-06-25 143912.png","path":"/profile/upload/2026/06/25/屏幕截图 2026-06-25 143912\_20260625144948A050.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-06-25T14:49:48","createdBy":"admin","updatedAt":"2026-06-25T14:49:48","updatedBy":"admin"}},{"id":653,"url":"/profile/upload/2026/06/25/屏幕截图 2026-06-25 143315\_20260625144943A049.png","name":"Height","type":2,"raw":{"id":653,"fileName":"屏幕截图 2026-06-25 143315.png","path":"/profile/upload/2026/06/25/屏幕截图 2026-06-25 143315\_20260625144943A049.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-06-25T14:49:43","createdBy":"admin","updatedAt":"2026-06-25T14:49:43","updatedBy":"admin"}},{"id":652,"url":"/profile/upload/2026/06/25/屏幕截图 2026-06-25 143225\_20260625144940A048.png","name":"Volume","type":2,"raw":{"id":652,"fileName":"屏幕截图 2026-06-25 143225.png","path":"/profile/upload/2026/06/25/屏幕截图 2026-06-25 143225\_20260625144940A048.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-06-25T14:49:40","createdBy":"admin","updatedAt":"2026-06-25T14:49:40","updatedBy":"admin"}},{"id":651,"url":"/profile/upload/2026/06/25/屏幕截图 2026-06-25 143100\_20260625144938A047.png","name":"Distance","type":2,"raw":{"id":651,"fileName":"屏幕截图 2026-06-25 143100.png","path":"/profile/upload/2026/06/25/屏幕截图 2026-06-25 143100\_20260625144938A047.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-06-25T14:49:38","createdBy":"admin","updatedAt":"2026-06-25T14:49:38","updatedBy":"admin"}},{"id":650,"url":"/profile/upload/2026/06/25/屏幕截图 2026-06-25 142929\_20260625144935A046.png","name":"Area","type":2,"raw":{"id":650,"fileName":"屏幕截图 2026-06-25 142929.png","path":"/profile/upload/2026/06/25/屏幕截图 2026-06-25 142929\_20260625144935A046.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-06-25T14:49:36","createdBy":"admin","updatedAt":"2026-06-25T14:49:36","updatedBy":"admin"}},{"id":649,"url":"/profile/upload/2026/06/25/空间高度测量\_20260625144933A045.png","name":"SpatialHeight","type":2,"raw":{"id":649,"fileName":"空间高度测量.png","path":"/profile/upload/2026/06/25/空间高度测量\_20260625144933A045.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-06-25T14:49:33","createdBy":"admin","updatedAt":"2026-06-25T14:49:33","updatedBy":"admin"}}]

### 空间网格（id: 2859）

#### 空间网格

基于网格对空间进行划分，当地形、建筑、物体穿越网格时，网格可发生变色

```javascript
const spatialGrid = new App.SpatialGrid({
  entityName: 'myName1',
  customId: 'my-heatmap-id',
  customData: { data: 'myCustomData' },
  location: [113.93985159904898, 22.52340627715, 18.256940267753663],
  GridSize: 120,
  GridNumber: [100, 50, 5],
});

const response = await App.Scene.Add(spatialGrid, {
  calculateCoordZ: {
    coordZRef: 'surface',
    coordZOffset: 12,
  },
});
console.log('空间网格 EID', spatialGrid.eid, response);
```

[{"id":688,"name":"企业微信截图\_17883312453085","url":"/profile/upload/2026/09/03/企业微信截图\_17883312453085\_20260903152510A084.png","type":2,"raw":{"id":688,"fileName":"企业微信截图\_17883312453085.png","path":"/profile/upload/2026/09/03/企业微信截图\_17883312453085\_20260903152510A084.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-09-03T15:25:11","createdBy":"admin","updatedAt":"2026-09-03T15:25:11","updatedBy":"admin"}}]

#### 衍生方法

```javascript
//更新
await spatialGrid.Update({
  GridSize: 100,
  GridNumber: [80, 40, 5],
});
//显隐
await spatialGrid.SetVisible(false);
//删除
await spatialGrid.Delete();
```

## 互联网地图服务

### 设置高德地图KEY（id: 1972）

#### 设置高德地图key

动态设置高德key

const jsondata = {

"userkey": "3d40affab7b6a1dedb2330a817e6e2bd"

}

const res = await App.cim.InternetMapCommon(jsondata);

#### 参数说明

|  |  |  |  |
| --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** |
| userkey | string | ✅ | 高德地图开放平台-开发者后台获取 |

### 搜索导航路径（id: 1973）

#### 搜索导航路径

创建两点之间的导航路线,提供三条导航路径.

需要提前设置高德地图key

​​

const entityObj = new App.InternetMapPath({

"coordType": "gcj02",

"startCoord": "121.48883000916418,31.251089484058205,10",

"endCoord": "121.49043985828526,31.243971677466156,10",

"naviType": "0",

"strategy": "0",

"customData": { //[可选] 定义路径数据; 更多样式，参考: WdpApi 实体覆盖物对象 --> 路径模块

"highlightColor": "", //[选填] 执行SelectNavipath时路径高亮颜色; 默认: 00ff7fff

"pathStyle": {

"type": "solid",

"width": 10,

"color": "bcff70ff"

},

"calculateCoordZ": {

"coordZRef": "altitude", //surface:表面; ground:地面; altitude:海拔

"coordZOffset": 20 //高度(单位:米)

}

}

});

const { success, result } = await App.Scene.Add(entityObj);

cache.set('mappath', entityObj);

#### 参数说明

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| 参数 | 类型 | 必填 | 取值范围 | 备注 |
| coordType | string | ✅ | wgs84, gcj02 | 坐标类型 |
| startCoord | string | ✅ |  | 起点坐标经纬度 |
| endCoord | string | ✅ |  | 终点坐标经纬度 |
| naviType | string | ✅ |  | 导航类型(0:驾车; 1:骑行; 2:自行车; 3:电动自行车) |
| strategy | string | ✅ |  | 出行策略, 仅针对驾车有效(0:高德推荐线路, 1:距离优先(仅返回一条); 2:速度最快; 3:躲避拥堵) |
| customData | object | 否 |  | 路径相关数据; customData 未定义时; 可自行注册事件回调函数并添加路径; |
| customData.highlightColor | string | 否 | HEXA,RGBA | 自定义执行SelectNavipath时路径高亮颜色; 默认:00ff7fff |
| customData.pathStyle.type | string | 否 | fit\_solid(贴合地面), solid, arrow, arrow\_dot, dashed\_dot, arrow\_dashed, railway | 路径样式类型 |
| customData.pathStyle.width | number | 否 | 正数 | 宽度, 单位米(在"adaptive\_solid"中, 单位像素) |
| customData.pathStyle.color | string | 否 | HEXA,RGBA | 颜色 |
| customData.calculateCoordZ.coordZRef | string | 否 | surface, ground, altitude | surface:表面; ground:地面; altitude:海拔; 默认: altitude:海拔 |
| customData.calculateCoordZ.coordZOffset | number | 否 |  | 高度(单位:米); 默认: 20米 |

[{"id":627,"name":"搜索导航路径","url":"/profile/upload/2026/02/08/搜索导航路径\_20260208202132A023.png","type":2,"raw":{"id":627,"fileName":"搜索导航路径.png","path":"/profile/upload/2026/02/08/搜索导航路径\_20260208202132A023.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-02-08T20:21:32","createdBy":"admin","updatedAt":"2026-02-08T20:21:32","updatedBy":"admin"}}]

#### 删除导航路径

```javascript
await entityObj.Delete();
```

#### 自定义导航路径样式

customData 未定义时; 可自行注册事件回调函数并添加路径; 或使用await App.Scene.Add(entityObj);回调的数据进行添加

​

App.Renderer.RegisterSceneEvent([

{

name: 'OnNaviPathResult', func: async function ({ result }) {

const naviPath = result.naviPathDetails || [];

if (naviPath.length > 0) {

for (let i = 0; i < naviPath.length; i++) {

const pathObj = new App.Path({

"polyline": {

"coordinates": naviPath[i].coordinates

},

"pathStyle": {

"type": "solid",

"width": 10,

"color": "bcff70ff"

}

});

const { success } = await App.Scene.Add(pathObj, {

"calculateCoordZ": {

"coordZRef": "altitude", //surface:表面; ground:地面; altitude:海拔

"coordZOffset": 20

}

});

}

}

}

}

]);

#### 回调信息

{

"success": true,

"message": "",

"result": {

"result": [

{

"duration": "1499.0",

"distance": "8580.0",

"trafficlights": "12.0",

"coordinates": [

[

121.49246215820312,

31.1287784576416,

0

],

[

121.49295043945312,

31.128520965576172,

0

],

[

121.49342346191406,

31.128253936767578,

0

]

],

"waypoints": "浦星公路;浦星公路;济阳路辅路;华夏西路;华夏西路;华夏西路;林浦路;"

},

{

"duration": "1366.0",

"distance": "14649.0",

"trafficlights": "4.0",

"coordinates": [

[

121.49246215820312,

31.1287784576416,

0

],

[

121.49295043945312,

31.128520965576172,

0

],

[

121.49342346191406,

31.128253936767578,

0

],

[

121.4935073852539,

31.12818717956543,

0

]

],

"waypoints": "浦星公路;浦星公路;济阳路辅路;"

}

],

"object": Object

"pathObjects": Object,

"poiObjects": Object

}

}

### 获取导航路径（id: 1974）

#### 获取导航路径

获取添加到场景中的导航路径对象数据

获取到的路径对象，操作属性与wdpapi路径模块相同

const res = await cache.get('mappath').GetNaviPath();

console.log(res);

// 示例: 显隐其中一条路径

await pathObj.SetVisible(false); // true: 显示; false: 隐藏

// 示例: 更新其中一条路径

await pathObj.Update(updateJson); //updateJson与wdpapi路径模块数据相同

// 示例: 删除其中一条路径

await pathObj.Delete();

// 示例: 显隐全部路径

await App.Scene.SetVisible(res.result.objects); // true: 显示; false: 隐藏

// 示例: 更新全部路径

await App.Scene.Update(res.result.objects, updateJson); //updateJson与wdpapi路径模块数据相同

// 示例: 删除全部路径

await App.Scene.Delete(res.result.objects);

// 示例: 聚焦路径

await App.CameraControl.Focus({

"rotation": {

"pitch": -85, //俯仰角;取值范围[-90~0]

"yaw": 0 //偏航角;取值范围[-180~180](0:东; 90:南; -90:北)

},

"distanceFactor": 0.6, //视野参数范围[0.1~1]; 占满屏幕百分比

"flyTime": 1, //过渡时长(单位:秒)

"entity": [res.result.objects[0]] //实体对象

});

// 示例: 点击路径聚焦

res.result.objects[0].onClick(async ({ result }) => {

const res = await entityFocus(result.object);

console.log(res);

})

#### ​附：updateJson数据

{

"polyline": {

"coordinates": [

[121.49968476, 31.24861346, 44],

[121.49956979, 31.25093239, 96],

[121.47613890, 31.23725069, 39]

]

},

"pathStyle": {

"type": "arrow",

"width": 100,

"color": "b4fed7ff", //HEXA或rgba(0,0,0,0.8)

"passColor": "ffb3deff"

},

"bVisible": true,

"entityName": "myName",

"customId": "myId1",

"customData": {

"data": "myCustomData"

}

}

#### 回调数据

{

success: true,

message: '',

result: {

objects: [Object, Object, ...]

}

}

### 选择导航路径（id: 1975）

#### 选择导航路径

选择地图提供三条导航路径其中之一。

执行Navipath时自行注册事件回调函数添加的路径不可用; 可自行执行路径对象Update等方式处理高亮

​ const jsondata = {

"naviId": "2" //导航路径id之一

}

const res = await cache.get('mappath').SelectNaviPath(jsondata);

#### 参数说明

|  |  |  |  |
| --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** |
| naviId | string | ✅ | 可选道路id; [1~3] (1:距离优先; 2:速度最快; 3:躲避拥堵) |

[{"id":626,"name":"选择导航路径","url":"/profile/upload/2026/02/08/选择导航路径\_20260208202131A022.png","type":2,"raw":{"id":626,"fileName":"选择导航路径.png","path":"/profile/upload/2026/02/08/选择导航路径\_20260208202131A022.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-02-08T20:21:32","createdBy":"admin","updatedAt":"2026-02-08T20:21:32","updatedBy":"admin"}}]

### N分钟生活圈（id: 1976）

#### N分钟生活圈

const jsondata = {

"coordType": "gcj02", // 坐标类型(wgs84/gcj02)

"targetCity": "021", // 城市ID; [选填(例如:010=北京)]

"coordinates": [121.47401451,31.240983,37],

"time": 50, // 预计出行时间范围(单位:分钟)

"type": 0, //出行类型: 0:汽车; 1:步行; 2:自行车; 3:电瓶车

"customData": {

"rangeStyle": {

"type": "loop\_line", //类型

"fillAreaType": "block", //底部区域填充类型

"height": 200, //围栏高度(单位:米)

"strokeWeight": 10, //底部轮廓线宽度(单位:米; 注: 区域中含有内环"innerLoops"时无效)

"color": "2097ffff" //HEXA或rgba(0,0,0,0.8)

},

"calculateCoordZ": { //[可选] 坐标类型及坐标高度; 最高优先级

"coordZRef": "ground",//surface:表面; ground:地面; altitude:海拔

"coordZOffset": 10 //高度(单位:米)

}

}

};

await App.cim.InternetMapLifeCircle(jsondata);

customData 未定义时; 可自行使用回调数据添加区域; 或使用await App.cim.InternetMapLifeCircle(jsondata);回调的数据添加;

App.Renderer.RegisterSceneEvent([

{

name: 'OnArrivalRangeResult', func: async function ({ result }) {

console.error(result)

const searchCoord = result?.coordinates || [];

if (searchCoord.length > 0) {

const range = new App.Range({

"polygon2D": {

"coordinates": [searchCoord]

},

"rangeStyle": {

"type": "loop\_line", //类型

"fillAreaType": "block", //底部区域填充类型

"height": 200, //围栏高度(单位:米)

"strokeWeight": 10, //底部轮廓线宽度(单位:米; 注: 区域中含有内环"innerLoops"时无效)

"color": "099cffff" //HEXA或rgba(0,0,0,0.8)

},

})

await App.Scene.Add(range, {

calculateCoordZ: {

coordZRef: "ground", //surface:表面;ground:地面;altitude:海拔

coordZOffset: 0 //高度(单位:米)

}

})

}

}

}

]);

#### ​参数说明

|  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| **参数** | | | **类型** | **必填** | **取值范围** | **备注** |
| coordType | | | string | ✅ |  | 场景坐标类型(wgs84,gcj02) |
| targetCity | | | array | ✅ |  | 城市ID, 若需要限定搜索范围则需要填写,比如:"北京" |
| coordinates | | | array | ✅ |  | 中心点坐标经纬度 |
| time | | | number | ✅ |  | 预计出行时间范围(单位:分钟) |
| type | | | string | ✅ |  | 出行方式(0:汽车; 1:步行; 2:自行车; 3:电瓶车) |
| customData | | | object | 否 |  | range相关数据; customData 未定义时; 可自行跟据回调数据添加range; |
| rangeStyle | | type | string | ✅ | wave, loop\_line, grid, stripe, bias | 围栏样式 |
| fillAreaType | string | ✅ | solid, block, block2, dot, dot2, dot3, dash\_line, radar | 封底样式 |
| height | number | ✅ | 正数 | 围栏高度,单位米 |
| strokeWeight | number | ✅ | 正数 | 封底轮廓线宽度,单位米 |
| color | string | ✅ | HEXA,RGBA | 整体颜色 |

##### 回调数据

{

"success": true,

"message": "",

"result": {

"rangeObjects": [object...],

"result": {

"coordinates": [

[

121.48081970214844,

31.096141815185547,

0

],

[

121.47600555419922,

31.09817886352539,

0

],

[

121.47565460205078,

31.09850311279297,

0

]

]

}

}

}

[{"id":628,"name":"n分钟生活圈","url":"/profile/upload/2026/02/08/n分钟生活圈\_20260208202132A024.png","type":2,"raw":{"id":628,"fileName":"n分钟生活圈.png","path":"/profile/upload/2026/02/08/n分钟生活圈\_20260208202132A024.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-02-08T20:21:32","createdBy":"admin","updatedAt":"2026-02-08T20:21:32","updatedBy":"admin"}}]

### 搜索POI[文字]（id: 1977）

#### POI搜索："文字" 搜索

const jsondata = {

"coordType": "gcj02",

"targetCity": "021", // 输入城市ID; [选填(例如:010=北京)]

"targetLocation": "上海城隍庙",

"customData": { // 定义POI数据[选填]

"poiStyle": {

"markerNormalUrl": "https://wdpapi.51aes.com/doc-static/images/static/markerNormal.png",

"markerActivateUrl": "https://wdpapi.51aes.com/doc-static/images/static/markerActive.png",

"markerSize": [50,114],

"labelContent": ["","76b2ffff","12"],

"labelContentOffset": [25,-100], //label内容偏移(x,y 单位:像素)

"labelTop": true //label是否置于marker顶层

},

"visible2D": { // [选填]

"camera": {

"hideDistance": 20000,//定义实体隐藏的距离(单位:米),相机超过此距离时,实体会被隐藏

"hideType": "default", //实体超出显示距离(none:不显示; default:圆圈显示)

"scaleMode": "2D" //是否受相机的透视影响(2D:不影响; 3D:影响)

}

},

"calculateCoordZ": { //[可选] 坐标类型及坐标高度; 最高优先级

"coordZRef":"surface",//surface:表面; ground:地面; altitude:海拔

"coordZOffset": 50 //高度(单位:米)

}

}

};

const { success, result } = await App.cim.InternetMapPoi(jsondata);

customData 未定义时; 可自行使用回调数据添加POI; 或使用await App.cim.InternetMapPoi(jsondata);回调的数据添加;

​App.Renderer.RegisterSceneEvent([

{

name: 'OnSearchPointResult', func: async function ({ result }) {

const searchCoord = result?.coordinates || [];

const searchNames = result?.names || [];

let \_\_poi = [];

if (searchCoord.length > 0) {

for (const key in searchCoord) {

const poi = new App.Poi({

"location": searchCoord[key],

"poiStyle": {

"markerNormalUrl": "http://wdpapi.51aes.com/doc-static/images/static/markerNormal.png",

"markerActivateUrl": "http://wdpapi.51aes.com/doc-static/images/static/markerActive.png",

"markerSize": [50, 114],

"labelBgImageUrl": "",

"labelBgSize": [1, 1],

"labelBgOffset": [0, 0], //x>0,y>0 向右、上偏移(x,y 单位:像素)

"labelContent": [searchNames[key], "8e99feff", "12"],

"labelContentOffset": [25, -100], //x>0,y>0 label内容 向右、下偏移(x,y 单位:像素)

"labelTop": true //label是否置于marker顶层

},

"visible2D": {

"camera": {

"hideDistance": 50000, //定义实体隐藏的距离(单位:米),相机超过此距离时,实体会被隐藏

"hideType": "default", //实体超出显示距离(none:不显示; default:圆圈显示)

"scaleMode": "2D" //是否受相机的透视影响(2D:不影响; 3D:影响)

}

}

})

\_\_poi.push(poi)

}

await App.Scene.Add(\_\_poi, {

calculateCoordZ: {

coordZRef: "ground", //surface:表面;ground:地面;altitude:海拔

coordZOffset: 10 //高度(单位:米)

}

})

}

}

}

]);

#### 参数说明

|  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| **参数** | | | **类型** | **必填** | **取值范围** | **备注** |
| coordType | | | string | ✅ | wgs84, gcj02 | 坐标类型 |
| targetCity | | | string | 否 |  | 城市ID,若需要限定搜索范围则需要填写,比如:"北京" |
| targetLocation | | | string | ✅ |  | 指定搜索地址 |
| customData | | | object | 否 |  | poi相关数据; customData 未定义时; 可自行跟据回调数据添加poi; |
| poiStyle | | markerNormalUrl | string | 是 |  | 正常状态,图片url地址,支持2种形式:  ·在线地址:如"http://wdpapi.51aes.com/doc-static/images/static/markerNormal.png"  ·本地地址:如"file:///D:/xxx/markerNormal.png"; D: 在线席位所在盘符 |
| markerActivateUrl | string | 是 |  | 激活状态,由鼠标划过或点击触发 |
| markerSize | string | 是 |  | marker大小(宽,高 单位:像素) |
| labelContent | array | 否 | ["文本内容", "ff0000ff", "50"] | 富文本; 格式: ["text", "color" ,"size"] color: HEXA格式 |
| labelContentOffset | array | 否 | [5,5] | label内容相对于label左上角偏移(x,y 单位:像素)；注: x为正向右, y为正向下 |
| labelTop | boolean | 否 | true, false | label是否置于marker顶层 |
| bVisible | | | boolean | 否 |  | 是否可见(true/false) |
| visible2D | camera | hideDistance | number | 否 | 正整数 | 定义实体隐藏的距离(单位:米),相机超过此距离时,实体会被隐藏 |
| hideType | string | 否 | none, default | 实体超出显示距离(none:不显示; default:圆圈显示) |
| scaleMode | string | 否 | 2D, 3D | 是否受相机的透视影响(2D:不影响; 3D:影响) |
| calculateCoordZ | | coordZRef | string | 否 | surface, ground, altitude | surface:表面; ground:地面; altitude:海拔; 默认: altitude:海拔 |
| coordZOffset | number | 否 |  | 高度(单位:米); 默认: 20米 |

[{"id":624,"name":"搜索POI","url":"/profile/upload/2026/02/08/搜索POI\_20260208202131A020.png","type":2,"raw":{"id":624,"fileName":"搜索POI.png","path":"/profile/upload/2026/02/08/搜索POI\_20260208202131A020.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-02-08T20:21:31","createdBy":"admin","updatedAt":"2026-02-08T20:21:31","updatedBy":"admin"}}]

### 搜索POI[多边形]（id: 1978）

#### 搜索POI[多边形]

const jsondata = {

"coordType": "gcj02",

"targetCity": "021", // 输入城市ID; [选填(例如:010=北京)]

"coordinates": [

[121.49572566,31.2394154,69],

[121.47284211,31.23560092,19],

[121.48849478,31.23736623,33]

],

"type":0, //0:综合查询; 1:餐饮服务; 2:购物服务; 3:体育休闲服务; 4:医疗保健服务; 5:住宿服务; 6:风景名胜; 7:商务住宅; 8:政府机构及社会团体; 9:科教文化服务; 10:交通设施服务; 11:金融保险服务

"customData": { // 定义POI数据[选填]

"poiStyle": {

"markerNormalUrl": "https://wdpapi.51aes.com/doc-static/images/static/markerNormal.png",

"markerActivateUrl": "https://wdpapi.51aes.com/doc-static/images/static/markerActive.png",

"markerSize": [50,114],

"labelContent": ["","76b2ffff","12"],

"labelContentOffset": [25,-100], //label内容偏移(x,y 单位:像素)

"labelTop": true //label是否置于marker顶层

},

"visible2D": { // [选填]

"camera": {

"hideDistance": 20000,//定义实体隐藏的距离(单位:米),相机超过此距离时,实体会被隐藏

"hideType": "default", //实体超出显示距离(none:不显示; default:圆圈显示)

"scaleMode": "2D" //是否受相机的透视影响(2D:不影响; 3D:影响)

}

},

"calculateCoordZ": { //[可选] 坐标类型及坐标高度; 最高优先级

"coordZRef":"surface",//surface:表面; ground:地面; altitude:海拔

"coordZOffset": 50 //高度(单位:米)

}

}

};

const { success, result } = await App.cim.InternetMapPoiByPolygon(jsondata);

customData 未定义时; 可自行使用回调数据添加POI; 或使用await App.cim.InternetMapPoiByPolygon(jsondata);回调的数据添加;

​App.Renderer.RegisterSceneEvent([

{

name: 'OnSearchPointByPolygonResult', func: async function ({ result }) {

const searchCoord = result?.coordinates || [];

const searchNames = result?.names || [];

let \_\_poi = [];

if (searchCoord.length > 0) {

for (const key in searchCoord) {

const poi = new App.Poi({

"location": searchCoord[key],

"poiStyle": {

"markerNormalUrl": "http://wdpapi.51aes.com/doc-static/images/static/markerNormal.png",

"markerActivateUrl": "http://wdpapi.51aes.com/doc-static/images/static/markerActive.png",

"markerSize": [50, 114],

"labelBgImageUrl": "",

"labelBgSize": [1, 1],

"labelBgOffset": [0, 0], //x>0,y>0 向右、上偏移(x,y 单位:像素)

"labelContent": [searchNames[key], "8e99feff", "12"],

"labelContentOffset": [25, -100], //x>0,y>0 label内容 向右、下偏移(x,y 单位:像素)

"labelTop": true //label是否置于marker顶层

},

"visible2D": {

"camera": {

"hideDistance": 50000, //定义实体隐藏的距离(单位:米),相机超过此距离时,实体会被隐藏

"hideType": "default", //实体超出显示距离(none:不显示; default:圆圈显示)

"scaleMode": "2D" //是否受相机的透视影响(2D:不影响; 3D:影响)

}

}

})

\_\_poi.push(poi)

}

await App.Scene.Add(\_\_poi, {

calculateCoordZ: {

coordZRef: "ground", //surface:表面;ground:地面;altitude:海拔

coordZOffset: 10 //高度(单位:米)

}

})

}

}

}

]);

#### 参数说明

|  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| **参数** | | | **类型** | **必填** | **取值范围** | **备注** |
| coordType | | | string | ✅ | wgs84, gcj02 | 坐标类型 |
| targetCity | | | string | 否 |  | 城市ID,若需要限定搜索范围则需要填写,比如:"北京" |
| coordinates | | | string[] | ✅ |  | 区域范围 |
| type | | | string | ✅ |  | 0:综合查询; 1:餐饮服务; 2:购物服务; 3:体育休闲服务; 4:医疗保健服务; 5:住宿服务; 6:风景名胜; 7:商务住宅; 8:政府机构及社会团体; 9:科教文化服务; 10:交通设施服务; 11:金融保险服务 |
| customData | | | object | 否 |  | poi相关数据; customData 未定义时; 可自行跟据回调数据添加poi; |
| poiStyle | | markerNormalUrl | string | 是 |  | 正常状态,图片url地址,支持2种形式:  ·在线地址:如"http://wdpapi.51aes.com/doc-static/images/static/markerNormal.png"  ·本地地址:如"file:///D:/xxx/markerNormal.png"; D: 在线席位所在盘符 |
| markerActivateUrl | string | 是 |  | 激活状态,由鼠标划过或点击触发 |
| markerSize | string | 是 |  | marker大小(宽,高 单位:像素) |
| labelContent | array | 否 | ["文本内容", "ff0000ff", "50"] | 富文本; 格式: ["text", "color" ,"size"] color: HEXA格式 |
| labelContentOffset | array | 否 | [5,5] | label内容相对于label左上角偏移(x,y 单位:像素)；注: x为正向右, y为正向下 |
| labelTop | boolean | 否 | true, false | label是否置于marker顶层 |
| bVisible | | | boolean | 否 |  | 是否可见(true/false) |
| visible2D | camera | hideDistance | number | 否 | 正整数 | 定义实体隐藏的距离(单位:米),相机超过此距离时,实体会被隐藏 |
| hideType | string | 否 | none, default | 实体超出显示距离(none:不显示; default:圆圈显示) |
| scaleMode | string | 否 | 2D, 3D | 是否受相机的透视影响(2D:不影响; 3D:影响) |
| calculateCoordZ | | coordZRef | string | 否 | surface, ground, altitude | surface:表面; ground:地面; altitude:海拔; 默认: altitude:海拔 |
| coordZOffset | number | 否 |  | 高度(单位:米); 默认: 20米 |

##### 回调数据

{

"success": true,

"message": "",

"result": {

"poiObjects": [object...],

"result": {

"names": [

"丁连村民公园",

"近浦村村民委员会",

"上海羿音文化传播有限公司",

],

"coordinates": [

[

121.48081970214844,

31.096141815185547,

0

],

[

121.47600555419922,

31.09817886352539,

0

],

[

121.47565460205078,

31.09850311279297,

0

]

]

}

}

}

[{"id":630,"name":"搜索POI多边形","url":"/profile/upload/2026/02/08/搜索POI多边形\_20260208202132A026.png","type":2,"raw":{"id":630,"fileName":"搜索POI多边形.png","path":"/profile/upload/2026/02/08/搜索POI多边形\_20260208202132A026.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-02-08T20:21:33","createdBy":"admin","updatedAt":"2026-02-08T20:21:33","updatedBy":"admin"}}]

### 搜索POI[圆形]（id: 1979）

#### POI搜索："圆形" 搜索

```javascript
const jsondata = {
  "coordType": "gcj02",
  "targetCity": "021", // 输入城市ID; [选填(例如:010=北京)]
  "coordinates": [121.46796508,31.23632859,46],
  "radius": 50, //半径(单位:米)
  "type":0, //0:综合查询; 1:餐饮服务; 2:购物服务; 3:体育休闲服务; 4:医疗保健服务; 5:住宿服务; 6:风景名胜; 7:商务住宅; 8:政府机构及社会团体; 9:科教文化服务; 10:交通设施服务; 11:金融保险服务

  "customData": { // 定义POI数据[选填]
    "poiStyle": {
      "markerNormalUrl": "https://wdpapi.51aes.com/doc-static/images/static/markerNormal.png",
      "markerActivateUrl": "https://wdpapi.51aes.com/doc-static/images/static/markerActive.png",
      "markerSize": [50,114],
      "labelContent": ["","76b2ffff","12"],
      "labelContentOffset": [25,-100], //label内容偏移(x,y 单位:像素)
      "labelTop": true //label是否置于marker顶层
    },
    "visible2D": { // [选填]
      "camera": {
        "hideDistance": 20000,//定义实体隐藏的距离(单位:米),相机超过此距离时,实体会被隐藏
        "hideType": "default", //实体超出显示距离(none:不显示; default:圆圈显示)
        "scaleMode": "2D" //是否受相机的透视影响(2D:不影响; 3D:影响)
      }
    },
    "calculateCoordZ": {  //[可选] 坐标类型及坐标高度; 最高优先级
      "coordZRef":"surface",//surface:表面; ground:地面; altitude:海拔
      "coordZOffset": 50 //高度(单位:米)
    }
  }

};

const { success, result } = await App.cim.InternetMapPoiByCircle(jsondata);
```

[{"id":631,"name":"搜索POI圆形","url":"/profile/upload/2026/02/08/搜索POI圆形\_20260208202132A027.png","type":2,"raw":{"id":631,"fileName":"搜索POI圆形.png","path":"/profile/upload/2026/02/08/搜索POI圆形\_20260208202132A027.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-02-08T20:21:33","createdBy":"admin","updatedAt":"2026-02-08T20:21:33","updatedBy":"admin"}}]

customData 未定义时; 可自行使用回调数据添加POI; 或使用await App.cim.InternetMapPoiByCircle(jsondata);回调的数据添加;

​

#### 参数说明

|  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| **参数** | | | **类型** | **必填** | **取值范围** | **备注** |
| coordType | | | string | ✅ | wgs84, gcj02 | 坐标类型 |
| targetCity | | | string | 否 |  | 城市ID,若需要限定搜索范围则需要填写,比如:"北京" |
| coordinates | | | string | ✅ |  | 指定搜索中心点坐标 |
| radius | | | string | ✅ |  | 指定搜索半径(单位:米) |
| type | | | string | ✅ |  | 0:综合查询; 1:餐饮服务; 2:购物服务; 3:体育休闲服务; 4:医疗保健服务; 5:住宿服务; 6:风景名胜; 7:商务住宅; 8:政府机构及社会团体; 9:科教文化服务; 10:交通设施服务; 11:金融保险服务 |
| customData | | | object | 否 |  | poi相关数据; customData 未定义时; 可自行跟据回调数据添加poi; |
| poiStyle | | markerNormalUrl | string | 是 |  | 正常状态,图片url地址,支持2种形式:  ·在线地址:如"http://wdpapi.51aes.com/doc-static/images/static/markerNormal.png"  ·本地地址:如"file:///D:/xxx/markerNormal.png"; D: 在线席位所在盘符 |
| markerActivateUrl | string | 是 |  | 激活状态,由鼠标划过或点击触发 |
| markerSize | string | 是 |  | marker大小(宽,高 单位:像素) |
| labelContent | array | 否 | ["文本内容", "ff0000ff", "50"] | 富文本; 格式: ["text", "color" ,"size"] color: HEXA格式 |
| labelContentOffset | array | 否 | [5,5] | label内容相对于label左上角偏移(x,y 单位:像素)；注: x为正向右, y为正向下 |
| labelTop | boolean | 否 | true, false | label是否置于marker顶层 |
| bVisible | | | boolean | 否 |  | 是否可见(true/false) |
| visible2D | camera | hideDistance | number | 否 | 正整数 | 定义实体隐藏的距离(单位:米),相机超过此距离时,实体会被隐藏 |
| hideType | string | 否 | none, default | 实体超出显示距离(none:不显示; default:圆圈显示) |
| scaleMode | string | 否 | 2D, 3D | 是否受相机的透视影响(2D:不影响; 3D:影响) |
| calculateCoordZ | | coordZRef | string | 否 | surface, ground, altitude | surface:表面; ground:地面; altitude:海拔; 默认: altitude:海拔 |
| coordZOffset | number | 否 |  | 高度(单位:米); 默认: 20米 |

##### 回调数据

{

"success": true,

"message": "",

"result": {

"poiObjects": [object...],

"result": {

"names": [

"丁连村民公园",

"近浦村村民委员会",

"上海羿音文化传播有限公司",

],

"coordinates": [

[

121.48081970214844,

31.096141815185547,

0

],

[

121.47600555419922,

31.09817886352539,

0

],

[

121.47565460205078,

31.09850311279297,

0

]

]

}

}

}

### 搜索POI[屏幕]（id: 1980）

#### 搜索POI[屏幕]

```javascript
const jsondata = {
  "coordType": "gcj02",
  "targetCity": "021", // 输入城市ID; [选填(例如:010=北京)]
  "type":0, //0:综合查询; 1:餐饮服务; 2:购物服务; 3:体育休闲服务; 4:医疗保健服务; 5:住宿服务; 6:风景名胜; 7:商务住宅; 8:政府机构及社会团体; 9:科教文化服务; 10:交通设施服务; 11:金融保险服务

  "customData": { // 定义POI数据[选填]
    "poiStyle": {
      "markerNormalUrl": "https://wdpapi.51aes.com/doc-static/images/static/markerNormal.png",
      "markerActivateUrl": "https://wdpapi.51aes.com/doc-static/images/static/markerActive.png",
      "markerSize": [50,114],
      "labelContent": ["","76b2ffff","12"],
      "labelContentOffset": [25,-100], //label内容偏移(x,y 单位:像素)
      "labelTop": true //label是否置于marker顶层
    },
    "visible2D": { // [选填]
      "camera": {
        "hideDistance": 20000,//定义实体隐藏的距离(单位:米),相机超过此距离时,实体会被隐藏
        "hideType": "default", //实体超出显示距离(none:不显示; default:圆圈显示)
        "scaleMode": "2D" //是否受相机的透视影响(2D:不影响; 3D:影响)
      }
    },
    "calculateCoordZ": {  //[可选] 坐标类型及坐标高度; 最高优先级
      "coordZRef":"surface",//surface:表面; ground:地面; altitude:海拔
      "coordZOffset": 50 //高度(单位:米)
    }
  }

};

const { success, result } = await App.cim.InternetMapPoiByScreen(jsondata);
```

[{"id":629,"name":"搜索POI屏幕","url":"/profile/upload/2026/02/08/搜索POI屏幕\_20260208202132A025.png","type":2,"raw":{"id":629,"fileName":"搜索POI屏幕.png","path":"/profile/upload/2026/02/08/搜索POI屏幕\_20260208202132A025.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-02-08T20:21:33","createdBy":"admin","updatedAt":"2026-02-08T20:21:33","updatedBy":"admin"}}]

customData 未定义时; 可自行使用回调数据添加POI; 或使用await App.cim.InternetMapPoiByScreen(jsondata);回调的数据添加;

​App.Renderer.RegisterSceneEvent([

{

name: 'OnSearchPointResult', func: async function ({ result }) {

const searchCoord = result?.coordinates || [];

const searchNames = result?.names || [];

let \_\_poi = [];

if (searchCoord.length > 0) {

for (const key in searchCoord) {

const poi = new App.Poi({

"location": searchCoord[key],

"poiStyle": {

"markerNormalUrl": "http://wdpapi.51aes.com/doc-static/images/static/markerNormal.png",

"markerActivateUrl": "http://wdpapi.51aes.com/doc-static/images/static/markerActive.png",

"markerSize": [50, 114],

"labelBgImageUrl": "",

"labelBgSize": [1, 1],

"labelBgOffset": [0, 0], //x>0,y>0 向右、上偏移(x,y 单位:像素)

"labelContent": [searchNames[key], "8e99feff", "12"],

"labelContentOffset": [25, -100], //x>0,y>0 label内容 向右、下偏移(x,y 单位:像素)

"labelTop": true //label是否置于marker顶层

},

"visible2D": {

"camera": {

"hideDistance": 50000, //定义实体隐藏的距离(单位:米),相机超过此距离时,实体会被隐藏

"hideType": "default", //实体超出显示距离(none:不显示; default:圆圈显示)

"scaleMode": "2D" //是否受相机的透视影响(2D:不影响; 3D:影响)

}

}

})

\_\_poi.push(poi)

}

await App.Scene.Add(\_\_poi, {

calculateCoordZ: {

coordZRef: "ground", //surface:表面;ground:地面;altitude:海拔

coordZOffset: 10 //高度(单位:米)

}

})

}

}

}

]);

#### 参数说明

|  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| **参数** | | | **类型** | **必填** | **取值范围** | **备注** |
| coordType | | | string | ✅ | wgs84, gcj02 | 坐标类型 |
| targetCity | | | string | 否 |  | 城市ID,若需要限定搜索范围则需要填写,比如:"北京" |
| type | | | string | ✅ |  | 0:综合查询; 1:餐饮服务; 2:购物服务; 3:体育休闲服务; 4:医疗保健服务; 5:住宿服务; 6:风景名胜; 7:商务住宅; 8:政府机构及社会团体; 9:科教文化服务; 10:交通设施服务; 11:金融保险服务 |
| customData | | | object | 否 |  | poi相关数据; customData 未定义时; 可自行跟据回调数据添加poi; |
| poiStyle | | markerNormalUrl | string | 是 |  | 正常状态,图片url地址,支持2种形式:  ·在线地址:如"http://wdpapi.51aes.com/doc-static/images/static/markerNormal.png"  ·本地地址:如"file:///D:/xxx/markerNormal.png"; D: 在线席位所在盘符 |
| markerActivateUrl | string | 是 |  | 激活状态,由鼠标划过或点击触发 |
| markerSize | string | 是 |  | marker大小(宽,高 单位:像素) |
| labelContent | array | 否 | ["文本内容", "ff0000ff", "50"] | 富文本; 格式: ["text", "color" ,"size"] color: HEXA格式 |
| labelContentOffset | array | 否 | [5,5] | label内容相对于label左上角偏移(x,y 单位:像素)；注: x为正向右, y为正向下 |
| labelTop | boolean | 否 | true, false | label是否置于marker顶层 |
| bVisible | | | boolean | 否 |  | 是否可见(true/false) |
| visible2D | camera | hideDistance | number | 否 | 正整数 | 定义实体隐藏的距离(单位:米),相机超过此距离时,实体会被隐藏 |
| hideType | string | 否 | none, default | 实体超出显示距离(none:不显示; default:圆圈显示) |
| scaleMode | string | 否 | 2D, 3D | 是否受相机的透视影响(2D:不影响; 3D:影响) |
| calculateCoordZ | | coordZRef | string | 否 | surface, ground, altitude | surface:表面; ground:地面; altitude:海拔; 默认: altitude:海拔 |
| coordZOffset | number | 否 |  | 高度(单位:米); 默认: 20米 |

##### 回调数据

{

"success": true,

"message": "",

"result": {

"poiObjects": [object...],

"result": {

"names": [

"丁连村民公园",

"近浦村村民委员会",

"上海羿音文化传播有限公司",

],

"coordinates": [

[

121.48081970214844,

31.096141815185547,

0

],

[

121.47600555419922,

31.09817886352539,

0

],

[

121.47565460205078,

31.09850311279297,

0

]

]

}

}

}

### 获取搜索POI（id: 1981）

#### 获取搜索POI

获取添加到场景中的POI对象数据

获取到的POI对象，操作属性与wdpapi POI模块相同

​/\* type:

name 搜索POI [文字]

polygon 搜索POI [多边形]

circle 搜索POI [圆形]

screen 搜索POI [屏幕]

\*/

const type = 'polygon'; //不填写则获取所有分类POI

const res = await App.cim.InternetMapPoiGet(type);

console.log(res);

// 示例: 获取其中一个分类poi信息

const poiObj = res.result.objects[type][0];

const { result } = await poiObj.Get();

console.log(result);

// 示例: 聚焦其中一个分类poi

const jsondata = {

"rotation": {

"pitch": -40, //俯仰角;取值范围[-90~0]

"yaw": 0 //偏航角;取值范围[-180~180](0:东; 90:南; -90:北)

},

"distanceFactor": 1, //视野参数范围[0.1~1]; 占满屏幕百分比

"flyTime": 1, //过渡时长(单位:秒)

"entity": [poiObj] //实体对象

}

await App.CameraControl.Focus(jsondata);

// 示例: 显隐其中一个分类poi

await poiObj.SetVisible(false); // true: 显示; false: 隐藏

// 示例: 更新其中一个分类poi

await poiObj.Update(updateJson); //updateJson与wdpapi POI模块数据相同

// 示例: 删除其中一个分类poi

await poiObj.Delete();

// 示例: 显隐其中一个分类全部poi

await App.Scene.SetVisible(res.result.objects[type]); // true: 显示; false: 隐藏

// 示例: 更新其中一个分类全部poi

await App.Scene.Update(res.result.objects[type], updateJson); //updateJson与wdpapi POI模块数据相同

// 示例: 删除其中一个分类全部poi

await App.Scene.Delete(res.result.objects[type]);

##### 附: updateJson数据

{

"location": [121.50007292, 31.22579403, 30],

"poiStyle": {

"markerNormalUrl": "http://wdpapi.51aes.com/doc-static/images/static/markerNormal.png",

"markerActivateUrl": "http://wdpapi.51aes.com/doc-static/images/static/markerActive.png",

"markerSize": [100, 228],

"labelBgImageUrl": "http://wdpapi.51aes.com/doc-static/images/static/LabelBg.png",

"labelBgSize": [200, 50],

"labelBgOffset": [50, 200], //x>0,y>0 向右、上偏移(x,y 单位:像素)

"labelContent": ["文本内容A", "ff0000ff", "24"],

"labelContentOffset": [5, 5], //x>0,y>0 label内容 向右、下偏移(x,y 单位:像素)

"labelTop": true //label是否置于marker顶层

},

"entityName": "myName",

"customId": "myId1",

"customData": {

"data": "myCustomData"

},

"bVisible": true,

"visible2D": {

"camera": {

"hideDistance": 2000, //定义实体隐藏的距离(单位:米),相机超过此距离时,实体会被隐藏

"hideType": "default", //实体超出显示距离(none:不显示; default:圆圈显示)

"scaleMode": "2D" //是否受相机的透视影响(2D:不影响; 3D:影响)

},

"interaction": { //被"交互"影响的可见性(POI有效)

"clickTop": true, //当发生点击(优先级高于滑过)时,需要显示在最上层

"hoverTop": true //当发生滑过时，需要显示在最上层

},

"entity": {

"overlapOrder": 1 //重叠层级; 数值越大越浮在最上层；范围[1~10]

}

}

}

##### 回调数据

{

success: true,

message: '',

result: {

objects: { 'name' | 'polygon' | 'circle' | 'screen': [Object, Object, ...] }

}

}

### 重置搜索POI（id: 1982）

#### 重置搜索POI

清除所有搜索的POI

/\* type:

name 搜索POI [文字]

polygon 搜索POI [多边形]

circle 搜索POI [圆形]

screen 搜索POI [屏幕]

\*/

const type = 'polygon'; //不填写则清除所有POI

const res = await App.cim.InternetMapPoiReset(type);

## 医院API(单独付费)

### 电梯管理（id: 1983）

#### 电梯管理

#### 创建电梯

创建电梯对象

const elevator = new App.HimElevator({

"location":[119.95510673416909,31.781511790696328,0],

"elevatorShaft":{ //电梯井

"top\_z":"110", //顶部高度

"width":"3", //电梯井宽度（电梯门方向为宽）

"length":"4", //电梯井进深

"crystalcolor":"ff4900ff", //电梯井水晶体颜色

"luminous":"0.2" //电梯井自发光强度

},

"elevator":{ //电梯

"color":"ff4900ff", //电梯水晶体颜色

"luminous":"0.2", //电梯自发光强度

"crystal":"true", //水晶体模式/模型模式

},

"window": {

"url": "http://wdpapi.51aes.com/doc-static/images/static/echarts.html",

"size": [500, 350], //window大小(单位:像素)

"offset": [0, 0],

"displayOnly":"true", //是否只同时显示一个window，为true时，自动关闭其他window

"initialState":"show" //初始状态，show or hide

},

"rotator":{"pitch": 0, "yaw": 30, "roll": 0}

})

const res = await App.Scene.Add(elevator, {

calculateCoordZ: {

coordZRef: "surface", //surface:表面;ground:地面;altitude:海拔

coordZOffset: 50 //高度(单位:米)；

}

});

#### 参数说明

|  |  |  |  |
| --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **参数说明** |
| coord | array | ✅ | 坐标点 lng,lat |
| elevatorShaft | object | ✅ | 电梯井相关属性 |
| elevatorShaft.width | string | ✅ | 电梯井宽度(单位:米) |
| elevatorShaft.long | string | ✅ | 电梯井进深(单位:米) |
| elevatorShaft.color | string | ✅ | 电梯井水晶体颜色 HEXA |
| elevatorShaft.luminous | string | ✅ | 电梯井自发光强度（0-1） |
| elevator | object | ✅ | 电梯相关属性 |
| elevator.color | string | ✅ | 电梯井水晶体颜色 HEXA |
| elevator.luminous | string | ✅ | 电梯水晶体状态自发光强度 |
| elevator.crystal | boolean | ✅ | true：水晶体模式 false：实体模型模式 |
| window | object | ✅ | window相关属性 |
| window.url | string | ✅ | window 链接 |
| window.size | array | ✅ | [500, 350], window长、宽(单位:像素) |
| window.offset | array | ✅ | [100, 200], window左上角相对于电梯模型中心点向右和向下的偏移量（单位：像素） |
| window.displayOnly | boolean | ✅ | true同时只显示一个window，展开一个window时，自动关闭上一个window |
| window.initialState | string | ✅ | window初始状态，show or hide |

[{"id":610,"name":"电梯","url":"/profile/upload/2026/02/08/电梯\_20260208202122A006.png","type":2,"raw":{"id":610,"fileName":"电梯.png","path":"/profile/upload/2026/02/08/电梯\_20260208202122A006.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-02-08T20:21:22","createdBy":"admin","updatedAt":"2026-02-08T20:21:22","updatedBy":"admin"}}]

#### 衍生方法

### 电梯样式更新

elevator.Update({

"elevatorShaft":{ //电梯井

"top\_z":"110", //顶部高度

"width":"3", //电梯井宽度（电梯门方向为宽）

"length":"4", //电梯井进深

"crystalcolor":"ff4900ff", //电梯井水晶体颜色

"luminous":"0.2" //电梯井自发光强度

},

"elevator":{ //电梯

"color":"ff4900ff", //电梯水晶体颜色

"luminous":"0.2", //电梯自发光强度

"crystal":"true" //水晶体模式/模型模式

},

"window": {

"url": "http://wdpapi.51aes.com/doc-static/images/static/echarts.html",

"size": [500, 350], //window大小(单位:像素)

"offset": [0, 0],

"displayOnly":"true", //是否只同时显示一个window，为true时，自动关闭其他window

"initialState":"show" //初始状态，show or hide

},

"rotator":{"pitch": 0, "yaw": 30, "roll": 0}

})

### 电梯显示/隐藏

elevator.SetVisible({

"visible":"true",

})

### **电梯高度设置**

elevator.setHeight({

"height":"65",//目标高度

"time":3 //到此的时间

})

### 电梯高亮

elevator.SetHighlight({

"color":"ff00ff66"， //高亮颜色颜色和透明度

"highlight":true //是否高亮

})

### window显示/隐藏

elevator.SetWindowVisible({visible:true,unique:true})

### 交互事件

//划入事件

{

"type": 1,

"event\_name": "OnElevatorHover",

"args": {

"eid": "-9151314259490715999"

}

}

//划出事件

{

"type": 1,

"event\_name": "OnElevatorUnhover",

"args": {

"eid": "-9151314259490715999"

}

}

//选中事件

{

"type": 1,

"event\_name": "OnElevatorClick",

"args": {

"eid": "-9151314259490715999"

}

}

//取消选中事件

{

"type": 1,

"event\_name": "OnElevatorUnclick",

"args": {

"eid": "-9151314259490715999"

}

}

### 空间管理（id: 1984）

#### 空间管理

#### 加载色块

通过geojson加载room色块

```javascript
const F1=new App.HimRoomBox({
    "visible": true,  //默认显示隐藏状态
    "units": "cm",  //单位
    "spaceInfoUrl": "http://47.108.200.15:8089/F2A2.geojson",  //geojson地址
    "scale3d": [    //缩放
        1,
        1,
        1
    ],
    "rotator": {   //旋转
        "pitch": 0,
        "roll": 0,
        "yaw": 0
    },
    "location": [    //楼层中心点坐标
        119.95553328148281,
        31.783464076386817,
        0
    ]
})  

App.Scene.Add(F1, {
  calculateCoordZ: {
    coordZRef: "surface", //surface:表面;ground:地面;altitude:海拔
    coordZOffset: 0//高度(单位:米)；
  }
})
```

[{"id":621,"name":"空间管理","url":"/profile/upload/2026/02/08/空间管理\_20260208202130A017.png","type":2,"raw":{"id":621,"fileName":"空间管理.png","path":"/profile/upload/2026/02/08/空间管理\_20260208202130A017.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-02-08T20:21:30","createdBy":"admin","updatedAt":"2026-02-08T20:21:30","updatedBy":"admin"}}]

geojson内容参考

```javascript
//参考文件：http://47.108.200.15:8089/AF1.geojson
//预定义属性：
"properties": {
                "fid": 1286,  //房间ID
                "spaceCode": "CZSD1-A6-F2-R1",  //房间属性，可选
                "basecolor": "00FF00FF",  //默认颜色，可选
                "highlightcolor": "FF0000FF",  //高亮颜色，可选
                "center": [    //中心点坐标，可选，如果缺省，则选择几何中心点作为房间中心点
                    -115084.968678619115963,
                    25831.596011279569211,
                    0.0
                ]
            },
```

#### 参数说明

|  |  |  |  |
| --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **参数说明** |
| spaceInfoUrl | string | ✅ | 空间信息路径 |
| units | string | ✅ | 单位： cm /m |
| visible | boolen | ✅ | 默认的显示/隐藏状态 |
| location | array | ✅ | 楼层中心点坐标 |
| scale3d | array | ✅ | 缩放 |
| rotator | array | ✅ | 旋转 |

#### 衍生方法

#### 色块的颜色控制

```javascript
SetRoomBoxColor(roomId: string, visible: boolean) //设置色块的颜色
//示例
F1.SetRoomBoxColor("1286","FF00FF")
```

#### 设置色块高亮效果

```javascript
SetHighlight(roomId: string, visible: boolean) //设置色块的高亮颜色
//示例
F1.SetHighlight("1286","FF00FF")
```

#### 显示/隐藏房间色块

SetRoomBoxVisible(roomId: string, visible: boolean) //显示/隐藏所有色块

F1.SetRoomBoxVisible("1286",false) //示例

#### 聚焦色块

```javascript
SetRoomBoxFocus(roomId: string, json = {
          distance: 100, // 距离(单位:米)
          flyTime: 0, // 飞行时间(单位:秒)
          rotation: { pitch: -30, yaw: 0 },
        }
)
//示例
F1.SetRoomBoxFocus("1286",  {
          distance: 100, // 距离(单位:米)
          flyTime: 0, // 飞行时间(单位:秒)
          rotation: { pitch: -30, yaw: 0 },
        }
)
```

#### 获取色块中心点坐标

```javascript
GetRoomBoxLocation(roomId: string) 
//示例：
F1.GetRoomBoxLocation(“1286”)
```

返回内容

```javascript
{
    "type": 0,
    "guid": "e0807a20-b4b2-11f0-ae6d-0f544291500e",
    "success": true,
    "result": {
        "center": [
            119.95475883940627,
            31.784122373081662,
            0.020117263793945312
        ]
    },
    "message": ""
}
```

#### 获取房间列表

```javascript
GetRoomBoxList() 
//示例：
F1.GetRoomBoxList()
```

返回内容

```javascript
{
    "type": 0,
    "guid": "3aea0900-b4b2-11f0-ae6d-0f544291500e",
    "success": true,
    "result": {
        "roomInfo": [
            {
                "roomId": "1286",
                "spaceCode": "CZSD1-A6-F2-R1",
                "baseColor": {
                    "r": 0,
                    "g": 0.00030352699104696512,
                    "b": 0,
                    "a": 1
                },
                "highlightColor": {
                    "r": 1,
                    "g": 0,
                    "b": 0,
                    "a": 0
                },
                "visible": true
            },
            {
                "roomId": "1287",
                "spaceCode": "CZSD1-A6-F2-R2",
                "baseColor": {
                    "r": 1,
                    "g": 1,
                    "b": 0,
                    "a": 1
                },
                "highlightColor": {
                    "r": 1,
                    "g": 0,
                    "b": 0,
                    "a": 1
                },
                "visible": true
            },
            {
                "roomId": "1288",
                "spaceCode": "CZSD1-A6-F2-R3",
                "baseColor": {
                    "r": 1,
                    "g": 1,
                    "b": 0,
                    "a": 1
                },
                "highlightColor": {
                    "r": 1,
                    "g": 0,
                    "b": 0,
                    "a": 1
                },
                "visible": true
            },
            {
                "roomId": "1289",
                "spaceCode": "CZSD1-A6-F2-R4",
                "baseColor": {
                    "r": 1,
                    "g": 1,
                    "b": 0,
                    "a": 1
                },
                "highlightColor": {
                    "r": 1,
                    "g": 0,
                    "b": 0,
                    "a": 1
                },
                "visible": true
            },
            {
                "roomId": "1290",
                "spaceCode": "CZSD1-A6-F2-R5",
                "baseColor": {
                    "r": 1,
                    "g": 1,
                    "b": 0,
                    "a": 1
                },
                "highlightColor": {
                    "r": 1,
                    "g": 0,
                    "b": 0,
                    "a": 1
                },
                "visible": true
            },
            {
                "roomId": "1291",
                "spaceCode": "CZSD1-A6-F2-R6",
                "baseColor": {
                    "r": 1,
                    "g": 1,
                    "b": 0,
                    "a": 1
                },
                "highlightColor": {
                    "r": 1,
                    "g": 0,
                    "b": 0,
                    "a": 1
                },
                "visible": true
            },
            {
                "roomId": "1292",
                "spaceCode": "CZSD1-A6-F2-R7",
                "baseColor": {
                    "r": 1,
                    "g": 1,
                    "b": 0,
                    "a": 1
                },
                "highlightColor": {
                    "r": 1,
                    "g": 0,
                    "b": 0,
                    "a": 1
                },
                "visible": true
            },
            {
                "roomId": "1293",
                "spaceCode": "CZSD1-A6-F2-R8",
                "baseColor": {
                    "r": 1,
                    "g": 1,
                    "b": 0,
                    "a": 1
                },
                "highlightColor": {
                    "r": 1,
                    "g": 0,
                    "b": 0,
                    "a": 1
                },
                "visible": true
            },
            {
                "roomId": "1294",
                "spaceCode": "CZSD1-A6-F2-R9",
                "baseColor": {
                    "r": 1,
                    "g": 1,
                    "b": 0,
                    "a": 1
                },
                "highlightColor": {
                    "r": 1,
                    "g": 0,
                    "b": 0,
                    "a": 1
                },
                "visible": true
            },
            {
                "roomId": "1295",
                "spaceCode": "CZSD1-A6-F2-R10",
                "baseColor": {
                    "r": 1,
                    "g": 1,
                    "b": 0,
                    "a": 1
                },
                "highlightColor": {
                    "r": 1,
                    "g": 0,
                    "b": 0,
                    "a": 1
                },
                "visible": true
            }
        ]
    },
    "message": ""
}
```

#### 交互事件

```javascript

//房间划入事件
 {"type":1,"event_name":"OnRoomBoxHover","args":{"fid":"229"}}
//房间划出事件
 {"type":1,"event_name":"OnRoomBoxHover","args":{"fid":"229"}}
//房间选中事件
 {"type":1,"event_name":"OnRoomBoxClick","args":{"fid":"214"}}
//房间取消选中事件
 {"type":1,"event_name":"OnRoomBoxUnClick","args":{"fid":"214"}}
```

### 附属设备管理（id: 1985）

#### 附属设备管理

#### 创建模板

创建一个通用模板，用以将通用的摆放方式复制到其他模型对象上

```javascript
const Template = new App.HimAttachedDevice({
"attachedEid":"-9151314258980702150",  //主模型的对象/eid
"devices":[
{
  "name":"m1",
  "location": [3, 0, 0],  //相对于主模型的位置
  "rotator": [0,0,0],
  "scale": [1, 1, 1],
   "show": true,
  "seedId": "9e96ab6d7874cd770780393d4ded73a7", //从DaaS中获取
},
{
  "name":"m2",
  "location": [0, 3, 0],  //相对于主模型的位置
  "rotator": [0,30,0],
  "scale": [1, 1, 1],
   "show": true,
  "seedId": "dcefe9fcf9161de62cbf55eee9f6400d", //从DaaS中获取
}
]}
);

const res = await App.Scene.Add(Template);
console.log(res);
```

[{"id":607,"name":"附属设备管理","url":"/profile/upload/2026/02/08/附属设备管理\_20260208202120A003.webp","type":2,"raw":{"id":607,"fileName":"附属设备管理.webp","path":"/profile/upload/2026/02/08/附属设备管理\_20260208202120A003.webp","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2026-02-08T20:21:20","createdBy":"admin","updatedAt":"2026-02-08T20:21:20","updatedBy":"admin"}}]

#### 参数说明

|  |  |  |  |
| --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **参数说明** |
| eidOfParentModel | object | ✅ | 主模型对象 |
| Childs | array | ✅ | 附属模型信息 |
| Childs.childName | string | ✅ | 附属模型命名，可自定义 |
| Childs.location | string | ✅ | 附属模型相对主模型的位置 |
| Childs.rotator | object | ✅ | 附属模型相对主模型的转角 |
| Childs.rotator.pitch | string | ✅ | 附属模型相对主模型的转角-俯仰角 |
| Childs.rotator.yaw | string | ✅ | 附属模型相对主模型的转角-偏航角 |
| Childs.rotator.roll | string | ✅ | 附属模型相对主模型的转角-滚动角 |
| scale3d | object | ✅ | 附属模型的缩放倍数 |
| seedId | string | ✅ | 附属模型的seedid daas中获取 |

#### 衍生方法

#### 附属设备管理

```javascript
Template.Create([
 {
    attachedEid: "-9151314259056988129",     //主模型EID
    attachedDeviceList: [
      { name: 'm1', show: false },  //附属模型状态
      { name: 'm2', show: true }
    ],
  },
   {
    attachedEid: "-9151314259056988128", 
    attachedDeviceList: [
      { name: 'm1', show: false }, //附属模型状态
      { name: 'm2', show: true }
    ],
  }
])
```

#### 删除附属设备

```javascript
Template.managementChildsModel({
Template:["-9151314259056988129"，"-9151314259056988128"  ]  //通过主模型eid删除它的附属设备，置空时删除该模板下所有的附属设备
})
```

#### 删除模板

```javascript
Template.Delete()
```

#### 获取附属设备列表

```javascript
Template.GetAll()
```

## 漫游操作

## 交通流行为(TIMAPI)

### 交通流（id: 2846）

#### 创建交通流

通过websocket接入数据实时交通流数据，同时接入的所有交通流包含的交通实体数据量不宜大于2000个

```javascript
const flow = new App.TrafficFlow({
  trafficDataUrl: 'ws://172.31.9.56:8088',//交通流WS地址
});

const response = await App.Scene.Add(flow);
if (response.success) {
  window.trafficFlow = flow;
  console.log('车流创建成功', flow.eid);
}
```

[{"id":622,"name":"创建交通流","url":"/profile/upload/2026/02/08/创建交通流\_20260208202130A018.gif","type":3,"raw":{"id":622,"fileName":"创建交通流.gif","path":"/profile/upload/2026/02/08/创建交通流\_20260208202130A018.gif","type":3,"used":0,"usedLocation":"交通流 -> 实时交通流","deleted":0,"createdAt":"2026-02-08T20:21:31","createdBy":"admin","updatedAt":"2026-02-08T20:21:31","updatedBy":"admin"}}]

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
                // vinfo中的内容为交通实体附加信息
                "target_trace_channel": 0  //碰撞通道编号，针对复杂立交等道路上下重叠的情况，可根据车辆所在匝道传入不同的碰撞通道编号，使车辆行驶在准确的匝道上。此功能需要在项目中对模型进行拆分处理，此参数缺省时，使用默认通道
                "color": "#FF0000", // 字符串类型。车身颜色：HEX颜色值 （通用功能）
                //交通体气泡相关内容：
                "BubblePlateNo": "京JLANQN",  //车牌号码
                "bubble_color": "#99DB09", //气泡颜色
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
```

#### 更新交通流数据源

更新车流数据源

```javascript
const response = await flow.Update({
  trafficDataUrl: 'ws://127.0.0.1:32000/traffic'
});
```

#### 控制车流运行状态相关衍生方法

控制车流暂停、恢复、查询开关、气泡和速度框等效果。

```javascript
//暂停车流
await flow.RunTrafficFlowAction('Pause');
//恢复车流
await flow.RunTrafficFlowAction('Play');
//开启车辆点击查询
await flow.RunTrafficFlowAction('EnableQuery');
//关闭车辆点击查询
await flow.RunTrafficFlowAction('DisableQuery');
//显示车辆气泡
await flow.RunTrafficFlowAction('ShowBubbles');
//隐藏车辆气泡
await flow.RunTrafficFlowAction('HideBubbles');
//显示速度包围盒
await flow.RunTrafficFlowAction('EnableSpeedBox');
//隐藏速度包围盒
await flow.RunTrafficFlowAction('DisableSpeedBox');
```

#### 查询车辆与车流信息

```javascript
//查询当前车流数据源信息
const flowInfo = await flow.GetTrafficFlowInfo();
//查询指定车辆,vehicleId: string
const vehicle = await flow.GetTrafficVehicleInfo('dkjj-car-00');
//查询全部当前车辆信息
const allVehicles = await flow.GetAllTrafficVehicleInfo();
//按接收顺序查询指定数量车辆信息 boolean, number
const latestVehicles = await flow.GetOrderedTrafficVehicleInfo(true, 20);
```

#### 交互事件监听

```javascript
// 车辆点击事件,开启车辆点击查询后生效
await App.Renderer.RegisterSceneEvent([
  {  
      name: 'OnTrafficVehicleClicked', func: async function (res) {   
         console.log(res)
          
      }
    }
])
/*车辆点击事件示例
{
  "success": true,
  "message": "OnTrafficVehicleClicked",
  "event_name": "OnTrafficVehicleClicked",
  "result": {
    "VehicleId": "01020101000",
    "VehicleInfo": "{\"vid\":\"01020101000\",\"vmodel\":\"01020101000\",\"vtype\":\"Ambulance\",\"coord_type\":\"Geo\",\"coord\":\"113.98051043626043,22.53648983613081\",\"vinfo\":{\"BubblePlateNo\":\"京HRKV8J\",\"color\":\"#D14150\",\"bubble_color\":\"#8AB7FE\",\"bubble_size\":\"500,350\",\"bubble_origin\":\"0\",\"bubble_offset\":\"0,0\",\"bubble_scale_policy\":\"auto\",\"bubble_min_scale\":\"0.12\",\"bubble_max_scale\":\"0.8\",\"bubble_fixed_scale\":\"0.8\",\"target_trace_channel\":1}}",
    "ClickPosition": "bubble"
  }
}*/
```

### 交通流相机行为（id: 2847）

#### 通过车辆ID触发相机跟随

将场景相机切换为指定车辆的跟随视角

```javascript
await App.TrafficCamAPI.FollowVehicleByID({
  vid: 'dkjj-car-00',  //车辆ID
  followMode: "follower",  //镜头模式None不跟随 follower第三人称、driver驾驶员视角、top顶部视角
  enableFollowControl: true,  //是否支持跟车状态下的镜头转动，follower模式下有效
});
```

[{"id":633,"name":"镜头跟车","url":"/profile/upload/2026/02/08/镜头跟车\_20260208202133A029.gif","type":3,"raw":{"id":633,"fileName":"镜头跟车.gif","path":"/profile/upload/2026/02/08/镜头跟车\_20260208202133A029.gif","type":3,"used":0,"usedLocation":"镜头 -> 镜头跟车","deleted":0,"createdAt":"2026-02-08T20:21:33","createdBy":"admin","updatedAt":"2026-02-08T20:21:33","updatedBy":"admin"}}]

#### 通过点击触发相机跟随

```javascript
await App.TrafficCamAPI.FollowVehicleByClick({
  clickToFollow: true,  //是否开启点击触发跟随状态
  followMode: "follower",  //镜头模式None不跟随 follower第三人称、driver驾驶员视角、top顶部视角
  enableFollowControl: true,  //是否支持跟车状态下的镜头转动，follower模式下有效
});
```

#### 取消跟随

```javascript
await App.TrafficCamAPI.CancelFollowVehicle();
```

#### 交互事件

```javascript
//跟车镜头状态切换
await App.Renderer.RegisterSceneEvent([
  {
      name: 'OnCamStatusChanged', func: async function (res) {
         console.log(res)
      
      }
    }
  ])
/*
事件示例
{
  "success": true,
  "message": "OnCamStatusChanged",
  "event_name": "OnCamStatusChanged",
  "result": {
    "info": {
      "vehicleId": "01010108001",
      "camMode": "Follower"
    }
  }
}
*/
```

### 场景镜头沿道路漫游（id: 2848）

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

```javascript
[
    {
      "Name": "WSK2+589",                //里程桩号
      "Heading": 5.8434575191740592,     //道路方向
      "Lat": 22.522518471481607,         //桩号坐标的纬度
      "Lng": 113.97579440904353          //桩号坐标的经度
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
```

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

```javascript
//相机变化回调事件
App.TrafficCamAPI.OnTrafficCamStatusChanged((info) => {
    console.log(info)
});
```

## 交通覆盖物(TIMAPI)

### 摄像头视场（id: 2850）

#### 创建摄像头视场

创建摄像机设备视锥，支持经纬度坐标和绑定到设备两种定位方式

```javascript
const cameraEffect = new App.TIMCamera({
  entityName: '设备视锥01',
  customId: 'tim-camera-001',
  bVisible: true,
  location: [113.98184, 22.53631], //原点坐标
  ID: '', //设备ID，如果不置空，会绑定到场景中预置的设备上，此时location不生效
  Color: '0ffff0FF', //视锥颜色
  XFOV: 90, //水平视场角
  YFOV: 50,  //垂直视场角
  YawValue: 90, //偏航角
  PitchValue: -10, //俯仰角
  Radius: 1000, //视锥半径
});
await App.Scene.Add(cameraEffect, {
  calculateCoordZ: {
    coordZRef: 'surface',
    coordZOffset: 0,
  }})
```

[{"id":616,"name":"摄像头","url":"/profile/upload/2026/02/08/摄像头\_20260208202126A012.png","type":2,"raw":{"id":616,"fileName":"摄像头.png","path":"/profile/upload/2026/02/08/摄像头\_20260208202126A012.png","type":2,"used":0,"usedLocation":"覆盖物 -> 摄像头","deleted":0,"createdAt":"2026-02-08T20:21:27","createdBy":"admin","updatedAt":"2026-02-08T20:21:27","updatedBy":"admin"}}]

#### 衍生方法

```javascript
//更新
await cameraEffect.Update({ XFOV: 120, YFOV: 60 });
//删除
await cameraEffect.Delete();
```

### 激光雷达视场（id: 2851）

#### 创建激光雷达特效

创建带扫掠效果的激光雷达特效，支持经纬度坐标和绑定到设备两种定位方式

```javascript
const radar = new App.TIMRadar({
  entityName: '雷达扫描01',
  customId: 'tim-radar-001',
  bVisible: true,
  location: [113.98184, 22.53631],   //坐标
  ID: '', //设备ID，如果不为空，使用设备坐标进行定位，location无效
  is360: false, //是否启用 360 度扫描
  Color: '0ffff0FF', //主体颜色
  ScanColor: 'fff000FF', //扫描颜色
  Speed: 0.3, //扫描速度
  opacity: 0.4, //透明度
  XFOV: 90, //水平视场角
  YFOV: 30, //垂直视场角
  ScanRange: 30, //扫描角度张角
  YawValue: 90, //偏航角
  PitchValue: -10, //俯仰角
  Radius: 1000  //扫描半径
});
await App.Scene.Add(radar, {
  calculateCoordZ: {
    coordZRef: 'surface',
    coordZOffset: 0,
  },
});
```

[{"id":609,"name":"激光雷达","url":"/profile/upload/2026/02/08/激光雷达\_20260208202120A005.jpg","type":2,"raw":{"id":609,"fileName":"激光雷达.jpg","path":"/profile/upload/2026/02/08/激光雷达\_20260208202120A005.jpg","type":2,"used":0,"usedLocation":"覆盖物 -> 激光雷达","deleted":0,"createdAt":"2026-02-08T20:21:21","createdBy":"admin","updatedAt":"2026-02-08T20:21:21","updatedBy":"admin"}}]

#### 衍生方法

```javascript
//更新
await radar.Update({ XFOV: 120, YFOV: 60 });
//删除
await radar.Delete();
```

### 毫米波雷达视场（id: 2852）

#### 创建毫米波雷达特效

创建毫米波雷达特效，支持经纬度坐标和绑定到设备两种定位方式

```javascript
const miwave = new App.TIMMiwave({
  entityName: '微波视场01',
  customId: 'tim-miwave-001',
  bVisible: true,
  location: [113.98184, 22.53631], //坐标
  ID: '', //设备ID，如果绑定到设备，location无效
  color: '0ffff0FF',//颜色
  XFOV: 90, //水平视场角
  YFOV: 30, //垂直视场角
  YawValue: 90, //偏航角
  PitchValue: 0, //俯仰角
  Radius: 1000 //半径
});
await App.Scene.Add(miwave, {
  calculateCoordZ: {
    coordZRef: 'surface',
    coordZOffset: 0,
  },
});
```

[{"id":611,"name":"毫米波雷达","url":"/profile/upload/2026/02/08/毫米波雷达\_20260208202123A007.png","type":2,"raw":{"id":611,"fileName":"毫米波雷达.png","path":"/profile/upload/2026/02/08/毫米波雷达\_20260208202123A007.png","type":2,"used":0,"usedLocation":"覆盖物 -> 毫米波雷达","deleted":0,"createdAt":"2026-02-08T20:21:23","createdBy":"admin","updatedAt":"2026-02-08T20:21:23","updatedBy":"admin"}}]

#### 衍生方法

```javascript
//更新
await miwave.Update({ opacity: 0.35, Radius: 3000 });
//删除
await miwave.Delete();
```

### 流量统计截面（id: 2853）

#### 创建流量统计截面

在两个经纬度端点之间创建统计截面，并按指定周期上报流量统计。

```javascript
const section = new App.TrafficSectionFlow({
  entityName: 'DKJJ截面01',
  customId: 'section-001',
  bVisible: true,
  startLonLat: [113.98028240734541,22.536210065523935], //截面起点
  endLonLat: [113.9802593024761,22.536310248880959], //截面终点
  opacity: 0.8, //透明度
  hexColor: '#FFB6C1', //颜色
  height: 1000, //高度
  reportSeconds: 10, //统计上报周期
});

await App.Scene.Add(section, {
  calculateCoordZ: {
    coordZRef: 'surface',
    coordZOffset: 0,
  },
});
```

[{"id":620,"name":"交通流统计截面","url":"/profile/upload/2026/02/08/交通流统计截面\_20260208202130A016.gif","type":3,"raw":{"id":620,"fileName":"交通流统计截面.gif","path":"/profile/upload/2026/02/08/交通流统计截面\_20260208202130A016.gif","type":3,"used":0,"usedLocation":"覆盖物 -> 交通流统计截面","deleted":0,"createdAt":"2026-02-08T20:21:30","createdBy":"admin","updatedAt":"2026-02-08T20:21:30","updatedBy":"admin"}}]

#### 衍生方法

```javascript
//更新截面参数
await section.Update({
  opacity: 0.5,
  hexColor: '#30FFFF',
  reportSeconds: 5,
});

//删除截面
await section.Delete();
```

#### 事件监听

```javascript
await App.Renderer.RegisterSceneEvent([
  {  
      name: 'OnSectionFlowStatistics', func: async function (res) {   
         console.log(res)
          
      }
    }
])

/* 事件示例
{
  "success": true,
  "message": "OnSectionFlowStatistics",
  "event_name": "OnSectionFlowStatistics",
  "result": {
    "eid": "882984425183248384",
    "data": [
      {
        "laneFullName": "Section",
        "avgSpeed": 0,
        "vehicleNum": 4 //通过的车辆数量
      }
    ]
  }
}
*/
```

### 车流围界（id: 2854）

#### 车流围界

设置车辆告警围界，按固定周期返回围界内的车辆ID。每个围界由业务 ID 和三维坐标点构成，传空数组可清空全部围界。围界无可视化效果

```javascript
await flow.SetBoundaryInfo([
  {
    boundaryId: 'zone-001', //围界ID
    positions: [  //围界坐标
      [113.98028240734541,22.536210065523935],
      [113.9802593024761,22.536310248880959],
      [113.97948454654802,22.536331721587828],
      [113.97948329177548,22.536231605618593]
    ],
  },
]);
```

#### 清空围界

```javascript
// 清空围界
await flow.SetBoundaryInfo([]);
```

#### 事件监听

```javascript
App.Scene.Covering.TrafficFlowBoundary.OnProcessAlertBoundary((result) => {
  console.log('车辆触发围界告警', result);
});

/* 事件示例
{
  "BoundaryAlerts": [
    {
      "BoundaryId": "zone-001", //围界编号
      "VehicleIds": [ //车辆ID
        "01010104001",
        "01010105001"
      ]
    }
  ]
}
*/
```

### 交通事件（id: 2855）

#### 交通事件

创建交通事件标记

```javascript
const trafficEvent = new App.TIMEvent({
  location: [119.95300506313519, 31.780575326087488, 0], //事件坐标
  rotator: { pitch: 0, yaw: 0, roll: 0 }, //姿态角度
  scale3d: [1, 1, 1], //缩放
  EventIndex: 0, //事件类型 0单车事故 1两车事故 2多车事故 3车辆起火 4抛洒物 5设备故障 6道路施工占道 7危险品泄露 8道路结冰 9锥桶 10障碍物当道
});

const response = await App.Scene.Add(trafficEvent, {
  calculateCoordZ: {
    coordZRef: 'surface',
    coordZOffset: 0.1,
  },
});
console.log('交通事件 EID', trafficEvent.eid, response);
```

[{"id":682,"url":"/profile/upload/2026/09/03/企业微信截图\_17883982227672\_20260903144943A078.png","name":"道路结冰","type":2,"raw":{"id":682,"fileName":"企业微信截图\_17883982227672.png","path":"/profile/upload/2026/09/03/企业微信截图\_17883982227672\_20260903144943A078.png","type":2,"used":0,"usedLocation":"覆盖物 -> 交通事件","deleted":0,"createdAt":"2026-09-03T14:49:44","createdBy":"admin","updatedAt":"2026-09-03T14:49:44","updatedBy":"admin"}},{"id":683,"url":"/profile/upload/2026/09/03/企业微信截图\_17883982517727\_20260903144943A079.png","name":"障碍物挡道","type":2,"raw":{"id":683,"fileName":"企业微信截图\_17883982517727.png","path":"/profile/upload/2026/09/03/企业微信截图\_17883982517727\_20260903144943A079.png","type":2,"used":0,"usedLocation":"覆盖物 -> 交通事件","deleted":0,"createdAt":"2026-09-03T14:49:44","createdBy":"admin","updatedAt":"2026-09-03T14:49:44","updatedBy":"admin"}},{"id":684,"url":"/profile/upload/2026/09/03/企业微信截图\_1788398124668\_20260903144943A080.png","name":"车辆起火","type":2,"raw":{"id":684,"fileName":"企业微信截图\_1788398124668.png","path":"/profile/upload/2026/09/03/企业微信截图\_1788398124668\_20260903144943A080.png","type":2,"used":0,"usedLocation":"覆盖物 -> 交通事件","deleted":0,"createdAt":"2026-09-03T14:49:44","createdBy":"admin","updatedAt":"2026-09-03T14:49:44","updatedBy":"admin"}},{"id":685,"url":"/profile/upload/2026/09/03/企业微信截图\_1788398237952\_20260903144943A081.png","name":"锥桶","type":2,"raw":{"id":685,"fileName":"企业微信截图\_1788398237952.png","path":"/profile/upload/2026/09/03/企业微信截图\_1788398237952\_20260903144943A081.png","type":2,"used":0,"usedLocation":"覆盖物 -> 交通事件","deleted":0,"createdAt":"2026-09-03T14:49:44","createdBy":"admin","updatedAt":"2026-09-03T14:49:44","updatedBy":"admin"}},{"id":686,"url":"/profile/upload/2026/09/03/企业微信截图\_17883978577339\_20260903144943A083.png","name":"单车事故","type":2,"raw":{"id":686,"fileName":"企业微信截图\_17883978577339.png","path":"/profile/upload/2026/09/03/企业微信截图\_17883978577339\_20260903144943A083.png","type":2,"used":0,"usedLocation":"覆盖物 -> 交通事件","deleted":0,"createdAt":"2026-09-03T14:49:44","createdBy":"admin","updatedAt":"2026-09-03T14:49:44","updatedBy":"admin"}},{"id":687,"url":"/profile/upload/2026/09/03/企业微信截图\_17883982055347\_20260903144943A082.png","name":"危险品泄露","type":2,"raw":{"id":687,"fileName":"企业微信截图\_17883982055347.png","path":"/profile/upload/2026/09/03/企业微信截图\_17883982055347\_20260903144943A082.png","type":2,"used":0,"usedLocation":"覆盖物 -> 交通事件","deleted":0,"createdAt":"2026-09-03T14:49:44","createdBy":"admin","updatedAt":"2026-09-03T14:49:44","updatedBy":"admin"}},{"id":679,"url":"/profile/upload/2026/09/03/企业微信截图\_17883978915787\_20260903144942A075.png","name":"两车事故","type":2,"raw":{"id":679,"fileName":"企业微信截图\_17883978915787.png","path":"/profile/upload/2026/09/03/企业微信截图\_17883978915787\_20260903144942A075.png","type":2,"used":0,"usedLocation":"覆盖物 -> 交通事件","deleted":0,"createdAt":"2026-09-03T14:49:43","createdBy":"admin","updatedAt":"2026-09-03T14:49:43","updatedBy":"admin"}},{"id":680,"url":"/profile/upload/2026/09/03/企业微信截图\_17883981843909\_20260903144943A076.png","name":"道路施工占道","type":2,"raw":{"id":680,"fileName":"企业微信截图\_17883981843909.png","path":"/profile/upload/2026/09/03/企业微信截图\_17883981843909\_20260903144943A076.png","type":2,"used":0,"usedLocation":"覆盖物 -> 交通事件","deleted":0,"createdAt":"2026-09-03T14:49:43","createdBy":"admin","updatedAt":"2026-09-03T14:49:43","updatedBy":"admin"}},{"id":681,"url":"/profile/upload/2026/09/03/企业微信截图\_17883981459999\_20260903144943A077.png","name":"抛洒物","type":2,"raw":{"id":681,"fileName":"企业微信截图\_17883981459999.png","path":"/profile/upload/2026/09/03/企业微信截图\_17883981459999\_20260903144943A077.png","type":2,"used":0,"usedLocation":"覆盖物 -> 交通事件","deleted":0,"createdAt":"2026-09-03T14:49:43","createdBy":"admin","updatedAt":"2026-09-03T14:49:43","updatedBy":"admin"}},{"id":678,"url":"/profile/upload/2026/09/03/企业微信截图\_17883981667939\_20260903144942A074.png","name":"设备故障","type":2,"raw":{"id":678,"fileName":"企业微信截图\_17883981667939.png","path":"/profile/upload/2026/09/03/企业微信截图\_17883981667939\_20260903144942A074.png","type":2,"used":0,"usedLocation":"覆盖物 -> 交通事件","deleted":0,"createdAt":"2026-09-03T14:49:42","createdBy":"admin","updatedAt":"2026-09-03T14:49:42","updatedBy":"admin"}}]

#### 更新/删除事件

```javascript
//更新事件
await trafficEvent.Update({
  bVisible: false,
  EventIndex: 6,
});
//删除事件
await trafficEvent.Delete();
```

## 信控行为(TIMAPI)

### 接入信控数据（id: 2856）

#### 信控功能

信控相关接口用于展示路口信号灯的灯态（颜色、图案）以及车道的通行状态

#### 创建信号线实体

批量创建交通信号线

```javascript
const signalEntity = new App.TIMSignalEntity({
  entityName: 'DKJJ信号线',
  customId: 'signal-group-001',
  bVisible: true,
  collisionChannel: -1, //碰撞通道，禁用时可传 -1
  signalLines: [
     {
            "NodeID": "21",  //路口ID
            //停止线端点坐标
            "coord1": [113.98185554110925,22.536318090830999],
            "coord2": [113.98185471592882,22.536281961779764],
            "customId": "1001",//停止线ID
            "Inclination":"30",  //倾斜角度（用以控制箭头图标的平行四边形倾斜度）
        },
        {
            "NodeID": "21",  //路口ID
            //停止线端点坐标
            "coord1": [113.98185471592882,22.536281961779864],
            "coord2": [113.9818541132154,22.536248210964072],
            "customId": "1002",//停止线ID
            "Inclination":"0",  //倾斜角度（用以控制箭头图标的平行四边形倾斜度）
        }
  ],
});
await App.Scene.Add(signalEntity, {
  calculateCoordZ: {
    coordZRef: 'surface',
    coordZOffset: 0,
  },
});
```

#### 更新和删除信号线实体

```javascript
await signalEntity.Update({ bVisible: false });
await signalEntity.Delete();
```

#### 接入信控数据

const signalController = new App.TIMSignalController({

uRL: 'ws://172.31.9.56:1234',

});

await App.Scene.Add(signalController);

#### 停止接入信控数据

```javascript
await signalController.Delete();
```

#### 信控数据样例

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
			"junctionid": "21",   //路口id
			"idtype": "1",   //信号灯ID是否全局唯一，1全局唯一  
			"phase": [
				{
					"phaseid": "1",   //相位id
					"color": "G",  //当前相位灯色 R红色 G绿色 Y黄色 OFF熄灭
					"turnlanesid": [
						{
							"id": 1001,"lane_type":"s"    //id：停止线ID  ;text：停止线上的文字；lane_type车道类型s直行 r右转 l左转  lr左右转 sr直行右转 sl直行左转 ut掉头  utl左转掉头
						},
						{
							"id": 1002,"lane_type":"s" 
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
							"id": 2001,"lane_type":"s" 
						},
						{
							"id": 2002,"lane_type":"s" 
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

## OpenDrive数据加载(TIMAPI)

### OpenDrive数据加载（id: 2857）

#### OpenDrive数据加载

加载高精路网数据

```javascript
const road = new App.TrafficOdRoad({
  Online: true,//是否使用在线模式
  AutoFocus: true,  //加载后是否自动聚焦
  Url: 'http://www.roads.cpm/city.xodr', // XODR 文件或服务地址
  Lon: 113.98, //中心经度 
  Lat: 22.536, //中心点纬度
  Height: 0, //高度
});
await App.Scene.Add(road);
```

#### 更新和删除路网

```javascript
await road.Update({ Url: 'ws://127.0.0.1:31000/road' });
await road.Delete();
```

## 人流行为(TIMAPI)

### 人流行为（id: 2858）

#### 创建人流

```javascript
连接websocket人流数据服务，在指定楼层显示实时人员及密度热力图。
```

```javascript
const humanFlow = new App.HumanFlow({
  trafficDataUrl: 'ws://127.0.0.1:31000/human',//人流 WebSocket 地址
  floor: [1, 1.5, 2, 2.5, 3],  //可用楼层列表
  heatMapSetting: { 
    cornerTopLeft: [113.9797, 22.5365],//热力图左上角经纬度
    cornerTopRight: [113.9802, 22.5365],//热力图右上角经纬度
    cornerBottomRight: [113.9802, 22.5361],//热力图右下角经纬度
    cornerBottomLeft: [113.9797, 22.5361], //热力图左下角经纬度
    colorGradient: [  //RGBA 渐变色数组
      [0, 0, 1, 0],
      [0, 1, 0, 0.7],
      [1, 1, 0, 0.9],
      [1, 0, 0, 1],
    ],
    minDensity: 0, //最小密度
    maxDensity: 5,  //最大密度
  },
});

await App.Scene.Add(humanFlow);
```

#### 筛选楼层

只显示指定高度对应的楼层人流和热力图。

```javascript
await humanFlow.FilterByFloor([1, 1.5, 2]);
```

#### 控制人流和热力图显隐

```javascript
await humanFlow.SetEffectsVisible(true, true); //(human, heatMap)
await humanFlow.SetEffectsVisible(false, true);
```

#### 删除人流

```javascript
const response = await humanFlow.Delete();
console.log(response.success ? '人流已删除' : response.message);
```
