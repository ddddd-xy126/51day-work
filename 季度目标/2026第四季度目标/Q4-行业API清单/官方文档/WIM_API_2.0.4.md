# WIM API 2.0.4

> 来源：https://wdpapidoc.51aes.com/apifunc/wdpapi （typeId=8, versionId=100），抓取于 2026-10-27

## WimAPI重要回调事件注册监听

### 注册监听创建算法（id: 652）

#### 注册监听创建算法

```javascript
App.Renderer.RegisterSceneEvent([
  {
    name: 'OnWimAlgorithmCreateSuccess',
    func: async (res) => {
      // 注册监听成功创建算法的回调，前端开发者通过监听到此回调后，进行后续业务开发
      console.log(res)
    }
  }
])
```

#### 监听到的创建算法回调事件

```javascript
{
    "event_name": "OnWimAlgorithmCreateSuccess", 
    "result": 
    {
        "EID": "",   //对应算法的EID
        "bSuccess": "true",   //算法创建成功与否
        "FrameNum":6  //创建成功时，返回本次创建算法，包含的所有时序总数
    }
}
```

### 注册监听播放算法（id: 654）

#### 注册监听播放算法

```javascript
App.Renderer.RegisterSceneEvent([
 {
    name: 'OnWimPlayFloodSuccess',
    func: async (res) => {
      // 注册监听播放算法的回调；回调中主要包含算法的EID、已播放时序的TimeIndex；前端开发者可通过监听播放到指定时序帧TimeIndex后，进行相关业务开发
      console.log(res)
  }
])
```

#### 监听到的播放算法回调事件

```javascript
{
    "event_name": "OnWimPlayFloodSuccess", 
    "result": 
    {
        "EID": "",   //算法对应的EID
        "TimeIndex": "1"  //当前第几帧播放完毕
    }
}
```

### 注册监听点击算法效果（id: 655）

#### 注册监听点击算法

```javascript
App.Renderer.RegisterSceneEvent([
 {
    name: 'WimFloodClickReturnValueEvent',
    func: async (res) => {
      // 注册监听在淹没或者流场显示的时候，鼠标点击对应热力、水体、流场粒子效果后返回的当前网格ID、当前时序或者是已播放算法的所有历史水深或者UV流速值
      console.log(res)
    }
  }
])
```

#### 监听到的点击算法回调事件

1.当算法为淹没算法时的点击回调

```javascript
{
    "success": true,
    "message": "WimFloodClickReturnValueEvent", 
    "event_name": "WimFloodClickReturnValueEvent", 
    "result": {
        "EID": "",   //对应算法EID
        "GridID": 80,   //鼠标点击到对应的网格ID
        "Value": 5.69,  //当前时序水深数据 
        "HistoryValue": [0, 0, 0, 1.7, 2.7, 5.6]   //历史已经加载过的数据，从时序1到当前时序的所有对应的水深数据数组
    }
}
```

2.当算法为流场算法时的点击回调

```javascript
{
    "success": true, 
    "message": "WimFlowClickReturnValueEvent", 
    "event_name": "WimFlowClickReturnValueEvent", 
    "result": 
    {
        "EID": "",   //对应算法EID
        "GridID": 23,    //鼠标点击到对应的网格ID
        "ValueV": 1.1,  //当前时序V向的流速值
        "ValueU": 2.0, //当前时序U向的流速值
        "HistoryValueV": [1.1, 5.0, 1.1, 5.0, 1.1],   //历史已经加载过的数据，从时序1到当前时序的所有对应的V向的流速值
        "HistoryValueU": [2.0, 5.0, 2.0, 5.0, 2.0]   //历史已经加载过的数据，从时序1到当前时序的所有对应的U向的流速值
    }
}
```

## 色卡功能

### 创建色卡（id: 665）

#### 创建带渐变过渡的色卡

```javascript
const res = await App.WIM.CustomColorCard.CreateCard({
    name: 'MyCard5',
    customId: '',
    color:[[30,123,255],[240,26,27]],
    anchor:
    [
        {
            name:'test1',
            position: 0.167,
            weight: 0.5,
            color: [16, 255, 187]
        },
        {
            name:'test2',
            position: 0.33,
            weight: 0.5,
            color: [82, 251, 29]
        },
        {
            name:'test3',
            position: 0.5,
            weight: 0.5,
            color: [243, 251, 9]
        },
        {
            name:'test4',
            position: 0.67,
            weight: 0.5,
            color: [255, 215, 13]
        },
        { 
            name:'test5',
            position: 0.83,
            weight: 0.5,
            color: [255, 113, 32]
        }
    ]
});
console.log(res);
if (res.success) {
    const cardObj = res.result.object;
    console.log(cardObj.eid)
    cache.set('colorCadObj', cardObj)
};
```

**参数描述：**

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **参数** | | **类型** | **必填** | **取值范围** | **备注** |
| name | | string | 是 |  | 色卡名称(唯一)，用户自定义即可 |
| customId | | string | 否 |  | 无需填写 |
| color | | array | 是 | 正整数 | 设置色卡从左至右的两端锚点RGB颜色 |
| anchor | name | string | 否 |  | 色卡的锚点名称 |
| position | float | 否 | 0~1 | 锚点相对于色卡的位置，0为色卡最左端，1为色卡最右端 |
| weight | float | 否 | 0~1 | 锚点颜色权重 |
| color | array | 否 | 正整数 | 设置色卡锚点的RGB颜色 |

**注意事项：**

● 色卡创建成功后，会返回一个色卡EID，供后续运行算法使用，目前所有EID不会自动保存在本地，每次打开场景重新创建后会自动改变；

● 权重取值效果示意参考为下图所示。

[{"id":404,"name":"色卡权重","url":"/profile/upload/2025/11/26/色卡权重\_20251126134702A006.png","type":2,"raw":{"id":404,"fileName":"色卡权重.png","path":"/profile/upload/2025/11/26/色卡权重\_20251126134702A006.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2025-11-26T13:47:02","createdBy":"admin","updatedAt":"2025-11-26T13:47:02","updatedBy":"admin"}}]

● 增加的锚点不可命名为Begin和End，因为在色卡创建时，左端和右端的两个端点默认会被系统命名为Begin和End，Begin和End也不能被删除；

● 上述示例代码所对应的色卡效果示意参考下图，此图在淹没业务中使用频率较高，因此用户可直接复制上述代码。

[{"id":402,"name":"色卡过渡","url":"/profile/upload/2025/11/26/色卡过渡\_20251126134702A004.png","type":2,"raw":{"id":402,"fileName":"色卡过渡.png","path":"/profile/upload/2025/11/26/色卡过渡\_20251126134702A004.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2025-11-26T13:47:02","createdBy":"admin","updatedAt":"2025-11-26T13:47:02","updatedBy":"admin"}}]

#### 创建非渐变过渡的色卡

● 若要实现各锚点颜色之间不需要渐变过渡，即纯色的色卡。则需要对各锚点的权重"weight"设置为1，并把右端点单独拿出来再加到锚点里去，如下代码所示，之所以要把右端点放到锚点中，是因为右端点右侧没有其他色卡了，权重的调整都是从左向右调的；

```javascript
const res = await App.WIM.CustomColorCard.CreateCard({
    name: 'MyCard6',
    customId: '',
    color:[[30,123,255],[240,26,27]],
    anchor:
    [
        {
            name:'test1',
            position: 0.142,
            weight: 1,
            color: [16, 255, 187]
        },
        {
            name:'test2',
            position: 0.285,
            weight: 1,
            color: [82, 251, 29]
        },
        {
            name:'test3',
            position: 0.428,
            weight: 1,
            color: [243, 251, 9]
        },
        {
            name:'test4',
            position: 0.571,
            weight: 1,
            color: [255, 215, 13]
        },
        { 
            name:'test5',
            position: 0.714,
            weight: 1,
            color: [255, 113, 32]
        },
        { 
            name:'test6',
            position: 0.857,
            weight: 1,
            color: [240, 26, 27]
        }
    ]
});
console.log(res);
if (res.success) {
    const cardObj = res.result.object;
    console.log(cardObj.eid)
    cache.set('colorCadObj', cardObj)
};
```

创建完此色卡后，再更新一下左端点的权重，即可完成，参考以下代码。

```javascript
let colorCadObj = cache.get('colorCadObj');
const res = await colorCadObj.UpdateCardPoint({
	name: 'Begin', // 更新锚点的名称
  	position: 0,
  	weight: 1,
  	color: [30, 123, 255],
});
console.log(res);
```

创建完此色卡后，再更新一下左端点的权重，即可完成，完成后的色卡效果参考下图。

[{"id":403,"name":"色卡不过渡","url":"/profile/upload/2025/11/26/色卡不过渡\_20251126134702A005.png","type":2,"raw":{"id":403,"fileName":"色卡不过渡.png","path":"/profile/upload/2025/11/26/色卡不过渡\_20251126134702A005.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2025-11-26T13:47:02","createdBy":"admin","updatedAt":"2025-11-26T13:47:02","updatedBy":"admin"}}]

### 更新色卡（id: 666）

#### 更新色卡

```javascript
let colorCadObj = cache.get('colorCadObj');
const res = await colorCadObj.UpdateCard({
    name: colorCadObj.CustomColorCardAtom.colorCardName, // 获取create时候的色卡对象的name
    color:[[198,29,251],[240,26,27]],
    anchor:
    [
        {
            name:'test1',
            position: 0.167,
            weight: 0.5,
            color: [16, 255, 187]
        },
        {
            name:'test2',
            position: 0.33,
            weight: 0.5,
            color: [82, 251, 29]
        },
        {
            name:'test3',
            position: 0.5,
            weight: 0.5,
            color: [243, 251, 9]
        },
        {
            name:'test4',
            position: 0.67,
            weight: 0.5,
            color: [255, 215, 13]
        },
        { 
            name:'test5',
            position: 0.83,
            weight: 0.5,
            color: [255, 113, 32]
        }
    ]
});
console.log(res);
```

**参数描述：**

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **参数** | | **类型** | **必填** | **取值范围** | **备注** |
| name | | string | 是 |  | 色卡名称(唯一)，用户自定义即可 |
| color | | array | 是 | 正整数 | 设置色卡从左至右的两端锚点RGB颜色 |
| anchor | name | string | 否 |  | 色卡的锚点名称 |
| position | float | 否 | 0~1 | 锚点相对于色卡的位置，0为色卡最左端，1为色卡最右端 |
| weight | float | 否 | 0~1 | 锚点颜色权重 |
| color | array | 否 | 正整数 | 设置色卡锚点的RGB颜色 |

### 色卡锚点编辑（id: 667）

#### 增加锚点

```javascript
let colorCadObj = cache.get('colorCadObj');
const res = await colorCadObj.AddCardPoint({
	name: 'test6', // 新增锚点的名称
  	position: 0.9,
  	weight: 0.5,
  	color: [139, 35, 35],
});
console.log(res);
```

**参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| name | string | 是 |  | 增加的色卡锚点的名称(唯一) |
| position | float | 是 | 0~1 | 锚点相对于色卡的位置，0为色卡最左端，1为色卡最右端 |
| weight | float | 是 | 0~1 | 锚点颜色权重 |
| color | array | 是 | 正整数 | 设置色卡锚点的RGB颜色 |

**注意事项：**

● 一次只可以增加一个锚点；

#### 更新锚点

```javascript
let colorCadObj = cache.get('colorCadObj');
const res = await colorCadObj.UpdateCardPoint({
	name: 'test6', // 更新锚点的名称
  	position: 0.83,
  	weight: 0.5,
  	color: [255, 113, 32],
});
console.log(res);
```

**参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| name | string | 是 |  | 被更新色卡锚点的名称(唯一) |
| position | float | 是 | 0~1 | 锚点相对于色卡的位置，0为色卡最左端，1为色卡最右端 |
| weight | float | 是 | 0~1 | 锚点颜色权重 |
| color | array | 是 | 正整数 | 设置色卡锚点的RGB颜色 |

**注意事项：**

● 一次只可以更新一个锚点；

#### 删除锚点

```javascript
let colorCadObj = cache.get('colorCadObj');
const res = await colorCadObj.RemoveCardPoint({
	name: 'test5', // 删除锚点的名称
});
console.log(res);
```

**参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| name | string | 是 |  | 删除的锚点名称(唯一) |

**注意事项：**

● 一次只可以删除一个锚点；

#### 获取锚点

```javascript
let colorCadObj = cache.get('colorCadObj');
const res = await colorCadObj.GetCardPoints(-1); // create时候获取的对象console.log(res);需要查询锚点的“position”；-1为获取全部锚点信息，填写0~1（必须之前已经设置过的锚点position）就可以获取对应锚点信息
console.log(res);
```

### 删除色卡（id: 668）

#### 删除色卡

```javascript
let colorCadObj = cache.get('colorCadObj');
// create时候获取的色卡对象
const res = await colorCadObj.RemoveCard();
console.log(res);
```

## 材质功能

### 热力材质（id: 669）

#### 创建热力材质

```javascript
const res = await App.WIM.Flood.CreateMaterial({
    mId: 'testM2',
    customId: '', 
    matBlur: 0.004,
    dataMax: 10,
    dataMin: 0.1,
    opacity: 0.8,
    heatMapMatIndex: 0
});
console.log(res);
if (res.success) {
    const heatMtl = res.result.object;
    console.log(heatMtl.eid)    
    cache.set('heatMapMaterial', heatMtl)
};
```

**参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| mId | string | 是 |  | 创建的热力材质编号(唯一) |
| customId | string | 否 |  | 无需填写 |
| matBlur | array | 是 | 0~1 | 模糊系数，系数越大越模糊，越小越接近网格形状 |
| dataMax | float | 是 |  | 热力效果的最大阈值 |
| dataMin | float | 是 |  | 热力效果的最小阈值 |
| opacity | array | 是 | 0~1 | 热力效果的透明度，0为完全透明，1为完全不透明 |
| heatMapMatIndex | int | 是 | 0、1、2 | 热力效果样式，0为普通样式，1为等值线样式，2:为降雨等值线 |

**注意事项：**

● 热力材质创建成功后，会返回一个材质EID，供后续运行算法使用，目前所有EID不会自动保存在本地，每次打开场景重新创建后会自动改变；

#### 更新热力材质

```javascript
let heatMapMaterial = cache.get('heatMapMaterial');
const res = await heatMapMaterial.UpdateMaterial({
    mId: 'testM2',
    customId: '', 
    matBlur: 0.001,
    dataMax: 5,
    dataMin: 0.1,
    opacity: 0.5,
    heatMapMatIndex: 0
});
console.log(res);
```

**参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| mId | string | 是 |  | 已创建的热力材质编号(唯一) |
| customId | string | 否 |  | 无需填写 |
| matBlur | array | 是 | 0~1 | 模糊系数，系数越大越模糊，越小越接近网格形状 |
| dataMax | float | 是 |  | 热力效果的最大阈值 |
| dataMin | float | 是 |  | 热力效果的最小阈值 |
| opacity | array | 是 | 0~1 | 热力效果的透明度，0为完全透明，1为完全不透明 |
| heatMapMatIndex | int | 是 | 0、1、2 | 热力效果样式，0为普通样式，1为等值线样式，2:为降雨等值线 |

#### 删除热力材质

```javascript
let heatMapMaterial = cache.get('heatMapMaterial');
const res = await heatMapMaterial.DeleteMaterial();
console.log(res);
```

### 水体材质（id: 670）

#### 创建水体材质

```javascript
const res = await App.WIM.Flood.CreateMaterial({
    mId: 'testM1',
    customId: '', 
    waterMatIndex: 1,
    matBlur: 0.004,
    GlobalWaveRotate: 180,
    WaveIntensity: 1,
    FoamMaskIntensity: 1
});
console.log(res);
if (res.success) {
    const waterMtl = res.result.object;
    console.log(waterMtl.eid)    
    cache.set('waterBodyMaterial', waterMtl)
};
```

**参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| mId | string | 是 |  | 创建的水体材质编号(唯一) |
| customId | string | 否 |  | 无需填写 |
| matBlur | array | 是 | 0~1 | 模糊系数，系数越大越模糊，越小越接近网格形状 |
| waterMatIndex | int | 是 | 0~7的整数 | 表示真实水体材质样式，内置八种类型，编号0~7 |
| GlobalWaveRotate | int | 是 | 0~360的整数 | 水体材质表面的水波纹流向角度 |
| WaveIntensity | array | 是 | 0~1 | 水体材质表面水波纹流动强度 |
| FoamMaskIntensity | array | 是 | 0~1 | 水体材质表面白色水花的强度 |

**注意事项：**

● 水体材质创建成功后，会返回一个材质EID，供后续运行算法使用，目前所有EID不会自动保存在本地，每次打开场景重新创建后会自动改变；

● “waterMatIndex”具体的水体材质对应的效果参考下图所示

[{"id":415,"name":"water0","url":"/profile/upload/2025/11/27/water0\_20251127170059A017.png","type":2,"raw":{"id":415,"fileName":"water0.png","path":"/profile/upload/2025/11/27/water0\_20251127170059A017.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2025-11-27T17:00:59","createdBy":"admin","updatedAt":"2025-11-27T17:00:59","updatedBy":"admin"}}]

[{"id":414,"name":"water1","url":"/profile/upload/2025/11/27/water1\_20251127170059A016.png","type":2,"raw":{"id":414,"fileName":"water1.png","path":"/profile/upload/2025/11/27/water1\_20251127170059A016.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2025-11-27T17:00:59","createdBy":"admin","updatedAt":"2025-11-27T17:00:59","updatedBy":"admin"}}]

[{"id":413,"name":"water2","url":"/profile/upload/2025/11/27/water2\_20251127170058A015.png","type":2,"raw":{"id":413,"fileName":"water2.png","path":"/profile/upload/2025/11/27/water2\_20251127170058A015.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2025-11-27T17:00:59","createdBy":"admin","updatedAt":"2025-11-27T17:00:59","updatedBy":"admin"}}]

[{"id":417,"name":"water3","url":"/profile/upload/2025/11/27/water3\_20251127170059A019.png","type":2,"raw":{"id":417,"fileName":"water3.png","path":"/profile/upload/2025/11/27/water3\_20251127170059A019.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2025-11-27T17:01:00","createdBy":"admin","updatedAt":"2025-11-27T17:01:00","updatedBy":"admin"}}]

[{"id":412,"name":"water4","url":"/profile/upload/2025/11/27/water4\_20251127170058A014.png","type":2,"raw":{"id":412,"fileName":"water4.png","path":"/profile/upload/2025/11/27/water4\_20251127170058A014.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2025-11-27T17:00:58","createdBy":"admin","updatedAt":"2025-11-27T17:00:58","updatedBy":"admin"}}]

[{"id":419,"name":"water5","url":"/profile/upload/2025/11/27/water5\_20251127170059A021.png","type":2,"raw":{"id":419,"fileName":"water5.png","path":"/profile/upload/2025/11/27/water5\_20251127170059A021.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2025-11-27T17:01:00","createdBy":"admin","updatedAt":"2025-11-27T17:01:00","updatedBy":"admin"}}]

[{"id":418,"name":"water6","url":"/profile/upload/2025/11/27/water6\_20251127170059A020.png","type":2,"raw":{"id":418,"fileName":"water6.png","path":"/profile/upload/2025/11/27/water6\_20251127170059A020.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2025-11-27T17:01:00","createdBy":"admin","updatedAt":"2025-11-27T17:01:00","updatedBy":"admin"}}]

[{"id":416,"name":"water7","url":"/profile/upload/2025/11/27/water7\_20251127170059A018.png","type":2,"raw":{"id":416,"fileName":"water7.png","path":"/profile/upload/2025/11/27/water7\_20251127170059A018.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2025-11-27T17:01:00","createdBy":"admin","updatedAt":"2025-11-27T17:01:00","updatedBy":"admin"}}]

#### 更新水体材质

```javascript
let waterBodyMaterial = cache.get('waterBodyMaterial');
const res = await waterBodyMaterial.UpdateMaterial({
    mId: 'testM1',
    customId: '', 
    waterMatIndex: 4,
    matBlur: 0.004,
    GlobalWaveRotate: 90,
    WaveIntensity: 0.5,
    FoamMaskIntensity: 1
});
console.log(res);
```

**参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| mId | string | 是 |  | 已创建的水体材质编号(唯一) |
| customId | string | 否 |  | 无需填写 |
| matBlur | array | 是 | 0~1 | 模糊系数，系数越大越模糊，越小越接近网格形状 |
| waterMatIndex | int | 是 | 0~7的整数 | 表示真实水体材质样式，内置八种类型，编号0~7 |
| GlobalWaveRotate | int | 是 | 0~360的整数 | 水体材质表面的水波纹流向角度 |
| WaveIntensity | array | 是 | 0~1 | 水体材质表面水波纹流动强度 |
| FoamMaskIntensity | array | 是 | 0~1 | 水体材质表面白色水花的强度 |

#### 删除水体材质

```javascript
let waterBodyMaterial = cache.get('waterBodyMaterial');
const res = await waterBodyMaterial.DeleteMaterial();
console.log(res);
```

### 流场材质（id: 671）

#### 创建流场材质

```javascript
const res = await App.WIM.Flood.CreateMaterial({
    mId: 'testM3',
    customId: '', 
    dataMax: 10,
    dataMin: 1,
    opacity: 1,
    flowMatStyle: 0,
    collnst: 10,
    speed: 20,
    nomalValue: 6,
    baseScale: 8,
    particleCountBase: 10
});
console.log(res);
if (res.success) {
    const flowMtl = res.result.object;
    console.log(flowMtl.eid)    
    cache.set('flowFieldMaterial', flowMtl)
};
```

**参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| mId | string | 是 |  | 创建的流场材质编号(唯一) |
| customId | string | 否 |  | 无需填写 |
| dataMax | float | 是 |  | 流场效果的最大阈值 |
| dataMin | float | 是 |  | 流场效果的最小阈值 |
| opacity | array | 是 | 0~1 | 流场效果的透明度，0为完全透明，1为完全不透明 |
| flowMatStyle | int | 是 | 0或1 | 流场粒子材质样式，0为流线粒子，1为箭头粒子 |
| collnst | int | 是 | 正整数 | 流场粒子亮度 |
| speed | int | 是 | 正整数 | 流场粒子速度 |
| nomalValue | int | 是 | 正整数 | 流场所有时段合矢量速度大小归一化值（粒子长度） |
| baseScale | int | 是 | 正整数 | 流场粒子大小 |
| particleCountBase | int | 是 | 正整数 | 流场粒子密度 |

**注意事项：**

●流场材质创建成功后，会返回一个材质EID，供后续运行算法使用，目前所有EID不会自动保存在本地，每次打开场景重新创建后会自动改变；

#### 更新流场材质

```javascript
let flowFieldMaterial = cache.get('flowFieldMaterial');
const res = await flowFieldMaterial.UpdateMaterial({
    mId: 'testM3',
    customId: '', 
    dataMax: 5,
    dataMin: 0.01,
    opacity: 0.8,
    flowMatStyle: 1,
    collnst: 50,
    speed: 30,
    nomalValue: 6,
    baseScale: 3,
    particleCountBase: 30
});
console.log(res);
```

**参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| mId | string | 是 |  | 已创建的流场材质编号(唯一) |
| customId | string | 否 |  | 无需填写 |
| dataMax | float | 是 |  | 流场效果的最大阈值 |
| dataMin | float | 是 |  | 流场效果的最小阈值 |
| opacity | array | 是 | 0~1 | 流场效果的透明度，0为完全透明，1为完全不透明 |
| flowMatStyle | int | 是 | 0或1 | 流场粒子材质样式，0为流线粒子，1为箭头粒子 |
| collnst | int | 是 | 正整数 | 流场粒子亮度 |
| speed | int | 是 | 正整数 | 流场粒子速度 |
| nomalValue | int | 是 | 正整数 | 流场所有时段合矢量速度大小归一化值 |
| baseScale | int | 是 | 正整数 | 流场粒子大小 |
| particleCountBase | int | 是 | 正整数 | 流场粒子密度 |

#### 删除流场材质

```javascript
let flowFieldMaterial = cache.get('flowFieldMaterial');
const res = await flowFieldMaterial.DeleteMaterial();
console.log(res);
```

## 淹没(SHP)算法功能

### 创建淹没(SHP)算法（id: 704）

#### 在线链接方式实时数据创建淹没(SHP)算法

```javascript
const res = await App.WIM.Flood.CreateAlgorithm({
    algorithmType: 'FloodForShp',
    customId: 'test01',
    customData: '',
    file: {
        tifURL: 'http://s3-cn-sh2.ufileos.com/plugin-public/DEM.tif?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=TOKEN_5452b067-9c2b-4c1a-b3be-ca7cc2617e80%2F20230728%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20230728T025106Z&X-Amz-Expires=3600&X-Amz-Signature=2122a76d403b6b0f4938a0c2b7f4cab757e7802b00b55b6f088592c26a239a48&X-Amz-SignedHeaders=host',
        //在WDP5.10版本开始，此链接路径支持渲染机本地路径，格式为：D:\\SHP4\\data\\test0720\\DEM.tif
        shpURL: 'http://s3-cn-sh2.ufileos.com/plugin-public/Grid.shp?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=TOKEN_5452b067-9c2b-4c1a-b3be-ca7cc2617e80%2F20230728%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20230728T025106Z&X-Amz-Expires=3600&X-Amz-Signature=3ab5ae6cf1d0e11dc06ecd58e3ad64acee07a41ce3319f82df2c6af5ba0cd2bc&X-Amz-SignedHeaders=host',
        shxURL: 'http://s3-cn-sh2.ufileos.com/plugin-public/Grid.shx?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=TOKEN_5452b067-9c2b-4c1a-b3be-ca7cc2617e80%2F20230728%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20230728T025106Z&X-Amz-Expires=3600&X-Amz-Signature=37470987ef9b649c59986c1d1bf5a59f756ee7d2138bef1cb84d02e121c93807&X-Amz-SignedHeaders=host',
        prjURL: 'http://s3-cn-sh2.ufileos.com/plugin-public/Grid.prj?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=TOKEN_5452b067-9c2b-4c1a-b3be-ca7cc2617e80%2F20230728%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20230728T025106Z&X-Amz-Expires=3600&X-Amz-Signature=3aacbaeaa0c5cebdd2c4fbd34be00b6446b3215923ca72f1de979bad78533ff6&X-Amz-SignedHeaders=host',
        dbfURL: 'http://s3-cn-sh2.ufileos.com/plugin-public/Grid.dbf?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=TOKEN_5452b067-9c2b-4c1a-b3be-ca7cc2617e80%2F20230728%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20230728T025106Z&X-Amz-Expires=3600&X-Amz-Signature=14356ce213c82923389520050812a6ec5e4ec67923b08cdc9f25b6650a5cc3ad&X-Amz-SignedHeaders=host',
        override: true
    },
    data: 
    [
        {
            valueArray: [1.1,1.2,1.3,1.4,1.5,1.6,1.7,1.8,1.9,2,2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,3,3.1,3.2,3.3,3.4],
            gridIdArray: [22,30,55,59,60,62,79,152,190,202,204,241,264,276,277,317,328,331,332,336,345,346,361,391]
        },
        {
            valueArray: [2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,3,3.1,3.2,3.3,3.4,3.5,3.6,3.7,3.8,3.9,4,4.1,4.2,4.3,4.4],
            gridIdArray: [22,30,55,59,60,62,79,152,190,202,204,241,264,276,277,317,328,331,332,336,345,346,361,391]
        },
        {
            valueArray: [5.1,5.2,5.3,5.4,5.5,5.6,5.7,5.8,5.9,6,6.1,6.2,6.3,6.4,6.5,6.6,6.7,6.8,6.9,7,7.1,7.2,7.3,7.4],
            gridIdArray: [22,30,55,59,60,62,79,152,190,202,204,241,264,276,277,317,328,331,332,336,345,346,361,391]
        },
        {
             valueArray: [1.1,1.2,1.3,1.4,1.5,1.6,1.7,1.8,1.9,2,2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,3,3.1,3.2,3.3,3.4],
             gridIdArray: [23,31,56,60,61,63,80,153,191,203,205,242,265,277,278,318,329,332,333,337,346,347,362,392]
        },
        {
             valueArray: [2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,3,3.1,3.2,3.3,3.4,3.5,3.6,3.7,3.8,3.9,4,4.1,4.2,4.3,4.4],
             gridIdArray: [23,31,56,60,61,63,80,153,191,203,205,242,265,277,278,318,329,332,333,337,346,347,362,392]
        },
        {
             valueArray: [5.1,5.2,5.3,5.4,5.5,5.6,5.7,5.8,5.9,6,6.1,6.2,6.3,6.4,6.5,6.6,6.7,6.8,6.9,7,7.1,7.2,7.3,7.4],
             gridIdArray: [23,31,56,60,61,63,80,153,191,203,205,242,265,277,278,318,329,332,333,337,346,347,362,392]
        }
        ......
    ]
});
console.log(res);
if (res.success) {
    const floodAlgorithm = res.result.object;
    console.log(floodAlgorithm.eid)    
    cache.set('floodShp', floodAlgorithm)
};
```

**参数描述：**

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **参数** | | **类型** | **必填** | **取值范围** | **备注** |
| algorithmType | | string | 是 |  | 需填入“FloodForShp” |
| customId | | string | 否 |  | 方案编号，虽是选填项，但建议填写，填写后支持下次通过创建渲染机本地方案号的方式创建淹没(SHP)算法 |
| customData | | string | 否 |  | 无需填写 |
| file | tifURL | string | 是 |  | 可访问的tif文件在线链接地址或渲染机本地路径，本地路径格式为：D:\\SHP4\\data\\test0720\\DEM.tif |
| shpURL | string | 是 |  | 可访问的shp文件在线链接地址或渲染机本地路径，路径格式同上 |
| shxURL | string | 是 |  | 可访问的shx文件在线链接地址或渲染机本地路径，路径格式同上 |
| prjURL | string | 是 |  | 可访问的prj文件在线链接地址或渲染机本地路径，路径格式同上 |
| dbfURL | string | 是 |  | 可访问的dbf文件在线链接地址或渲染机本地路径，路径格式同上 |
| override | boolean | 是 |  | 需要创建新方案或对已有方案进行覆盖时填true，只是读已有方案数据填false |
| data | valueArray | array | 是 |  | 对应时序下各网格的水深数组，数值需和网格ID对齐 |
| gridIdArray | array | 是 |  | 对应时序下各网格的ID数组 |

**注意事项：**

● 淹没(SHP)算法创建成功后，会返回一个算法EID，供后续运行算法使用，目前所有EID不会自动保存在本地，每次打开场景重新创建后会自动改变；

● 当"customId"不为空时，淹没(SHP)算法创建完成后会在渲染机的以下目录地址自动生成相同命名的文件夹，文件夹中包含了下载的基底文件和时序数据；

项目名称\content\WimData\FloodShp\和"customId"同名的方案号

[{"id":429,"name":"淹没算法创建路径","url":"/profile/upload/2025/11/28/淹没算法创建路径\_20251128141723A031.png","type":2,"raw":{"id":429,"fileName":"淹没算法创建路径.png","path":"/profile/upload/2025/11/28/淹没算法创建路径\_20251128141723A031.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2025-11-28T14:17:23","createdBy":"admin","updatedAt":"2025-11-28T14:17:23","updatedBy":"admin"}}]

以上图为例，“DK15\_SJ202307130004”为项目名称，“test01”就是"customId"。

● 当"customId"为空时，淹没(SHP)算法创建完成后会在渲染机的以下目录地址自动生成以“default”为命名的文件夹，文件夹中包含了下载的基底文件和时序数据；

#### 渲染机本地的方案号的方式创建淹没(SHP)算法

```javascript
const res = await App.WIM.Flood.CreateAlgorithm({
    algorithmType: 'FloodForShp',
    customId: 'test01',
    customData: '',
    file: {
        tifURL: '',
        shpURL: '',
        shxURL: '',
        prjURL: '',
        dbfURL: '',
        override: false
    },
    data: []
});
console.log(res);
if (res.success) {
    const floodAlgorithm = res.result.object;
    console.log(floodAlgorithm.eid)    
    cache.set('floodShp', floodAlgorithm)
};
```

**参数描述：**

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **参数** | | **类型** | **必填** | **取值范围** | **备注** |
| algorithmType | | string | 是 |  | 需填入“FloodForShp” |
| customId | | string | 是 |  | 渲染机本地指定目录下的文件夹名称 |
| customData | | string | 否 |  | 无需填写 |
| file | tifURL | string | 否 |  | 可访问的tif文件在线链接地址，无需填写 |
| shpURL | string | 否 |  | 可访问的shp文件在线链接地址，无需填写 |
| shxURL | string | 否 |  | 可访问的shx文件在线链接地址，无需填写 |
| prjURL | string | 否 |  | 可访问的prj文件在线链接地址，无需填写 |
| dbfURL | string | 否 |  | 可访问的dbf文件在线链接地址，无需填写 |
| override | boolean | 是 |  | 填写“false”即可 |
| data | | array | 否 |  | 无需填写 |

**注意事项：**

● 淹没(SHP)算法创建成功后，会返回一个算法EID，供后续运行算法使用，目前所有EID不会自动保存在本地，每次打开场景重新创建后会自动改变；

● 要使用渲染机本地方案号的方式创建算法，需要事先在指定路径下创建和“customId”相同的文件夹，如下图所示：

项目名称\content\WimData\FloodShp\和"customId"同名的方案号

[{"id":429,"name":"淹没算法创建路径","url":"/profile/upload/2025/11/28/淹没算法创建路径\_20251128141723A031.png","type":2,"raw":{"id":429,"fileName":"淹没算法创建路径.png","path":"/profile/upload/2025/11/28/淹没算法创建路径\_20251128141723A031.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2025-11-28T14:17:23","createdBy":"admin","updatedAt":"2025-11-28T14:17:23","updatedBy":"admin"}}]

● 方案文件夹下的内容需满足两点

① 淹没(SHP)算法用的基底文件：包含tif和shp

② 淹没(SHP)算法用的各时序的网格编号及水深数据

[{"id":431,"name":"淹没算法创建数据","url":"/profile/upload/2025/11/28/淹没算法创建数据\_20251128142133A033.png","type":2,"raw":{"id":431,"fileName":"淹没算法创建数据.png","path":"/profile/upload/2025/11/28/淹没算法创建数据\_20251128142133A033.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2025-11-28T14:21:33","createdBy":"admin","updatedAt":"2025-11-28T14:21:33","updatedBy":"admin"}}]

GridIDArray1.json的示例数据：

```javascript
{
    "gridIDArray": [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40]
}
```

ValueArray1.json的示例数据：

```javascript
{
    "valueArray": [5.2, 1.1, 8.5, 2.5, 9.9, 0.7, 0.7, 1.3, 9.0, 0.6, 0.2, 2.6, 6.1, 5.0, 1.9, 9.1, 4.2, 2.4, 2.6, 9.1, 2.7, 5.5, 8.0, 7.7, 7.1, 8.4, 5.8, 6.0, 3.4, 6.1, 0.8, 1.6, 7.1, 2.8, 7.0, 1.8, 1.8, 4.1, 9.4, 8.6]
}
```

#### 渲染机本地异步加载处理创建淹没(SHP)算法

```javascript
const res = await App.WIM.Flood.CreateAlgorithm({
    algorithmType: 'FloodForShp',
    customId: 'test01',
    customData: '',
    customDataPath: 'F:/ws/GDAL/data',
    file: {
        tifURL: 'F:/ws/GDAL/data/XXX.tif',
        shpURL: '',
        shxURL: '',
        prjURL: '',
        dbfURL: '',
        timesTifURLArray: [],
        timesJsonURL:'F:/ws/GDAL/data',
        override: false,
        Async: true
    },
    data: []
});
console.log(res);
if (res.success) {
    const floodAlgorithm = res.result.object;
    console.log(floodAlgorithm.eid)    
    cache.set('floodShp', floodAlgorithm)
};
```

**参数描述：**

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **参数** | | **类型** | **必填** | **取值范围** | **备注** |
| algorithmType | | string | 是 |  | 需填入“FloodForShp” |
| customId | | string | 是 |  | 用户自定义的方案号名，成功运行接口后会在渲染机本地指定目录下生成对应方案号名称的文件夹。用户也可以在指定目录下事先创建此文件夹后，在接口中填入对应方案名。 |
| customData | | string | 否 |  | 无需填写 |
| customDataPath | | string | 否 |  | 无需填写；  当不填的情况下，需要在方案号命名的文件夹下有“OutFlood”文件夹，并且这个文件夹下有预转制过的"Grid.tif"文件；  当填写的情况下，此路径为渲染机含有“OutFlood”文件夹的根目录路径；  **备注：网格和DEM的预转制工具具体请询问商务，同项目一同提供** |
| file | tifURL | string | 否 |  | 可访问的tif文件在线链接地址，无需填写；  当不填的情况下，需要在方案号命名的文件夹下有“DEM.tif”文件；  当填写的情况下，此路径为“DEM.tif”所在渲染机本地绝对路径地址； |
| shpURL | string | 否 |  | 可访问的shp文件在线链接地址，无需填写 |
| shxURL | string | 否 |  | 可访问的shx文件在线链接地址，无需填写 |
| prjURL | string | 否 |  | 可访问的prj文件在线链接地址，无需填写 |
| dbfURL | string | 否 |  | 可访问的dbf文件在线链接地址，无需填写 |
| timesTifURLArray | string | 否 |  | 无需填写 |
| timesJsonURL | string | 否 |  | 无需填写；  当不填的情况下，需要在方案号命名的文件夹下有各时序的网格及对应水深的JSON文件；  当填写的情况下，此路径为渲染机上含有各时序的网格及对应水深JSON文件的绝对路径； |
| override | boolean | 是 |  | 填写“false”即可 |
| Async | boolean | 是 |  | 填写“true”即可 |
| data | | array | 否 |  | 无需填写 |

**注意事项：**

● 淹没(SHP)算法创建成功后，会返回一个算法EID，供后续运行算法使用，目前所有EID不会自动保存在本地，每次打开场景重新创建后会自动改变；

#### 使用http协议数据创建淹没(SHP)算法

```javascript
const res = await App.WIM.Flood.CreateAlgorithm({
    algorithmType: 'FloodForShp',
    customId: 'test01',
    customData: '',
    file: {
        tifURL: 'http://s3-cn-sh2.ufileos.com/plugin-public/DEM.tif?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=TOKEN_5452b067-9c2b-4c1a-b3be-ca7cc2617e80%2F20230728%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20230728T025106Z&X-Amz-Expires=3600&X-Amz-Signature=2122a76d403b6b0f4938a0c2b7f4cab757e7802b00b55b6f088592c26a239a48&X-Amz-SignedHeaders=host',
        //在WDP5.10版本开始，此链接路径支持渲染机本地路径，格式为：D:\\SHP4\\data\\test0720\\DEM.tif
        shpURL: 'http://s3-cn-sh2.ufileos.com/plugin-public/Grid.shp?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=TOKEN_5452b067-9c2b-4c1a-b3be-ca7cc2617e80%2F20230728%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20230728T025106Z&X-Amz-Expires=3600&X-Amz-Signature=3ab5ae6cf1d0e11dc06ecd58e3ad64acee07a41ce3319f82df2c6af5ba0cd2bc&X-Amz-SignedHeaders=host',
        shxURL: 'http://s3-cn-sh2.ufileos.com/plugin-public/Grid.shx?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=TOKEN_5452b067-9c2b-4c1a-b3be-ca7cc2617e80%2F20230728%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20230728T025106Z&X-Amz-Expires=3600&X-Amz-Signature=37470987ef9b649c59986c1d1bf5a59f756ee7d2138bef1cb84d02e121c93807&X-Amz-SignedHeaders=host',
        prjURL: 'http://s3-cn-sh2.ufileos.com/plugin-public/Grid.prj?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=TOKEN_5452b067-9c2b-4c1a-b3be-ca7cc2617e80%2F20230728%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20230728T025106Z&X-Amz-Expires=3600&X-Amz-Signature=3aacbaeaa0c5cebdd2c4fbd34be00b6446b3215923ca72f1de979bad78533ff6&X-Amz-SignedHeaders=host',
        dbfURL: 'http://s3-cn-sh2.ufileos.com/plugin-public/Grid.dbf?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=TOKEN_5452b067-9c2b-4c1a-b3be-ca7cc2617e80%2F20230728%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20230728T025106Z&X-Amz-Expires=3600&X-Amz-Signature=14356ce213c82923389520050812a6ec5e4ec67923b08cdc9f25b6650a5cc3ad&X-Amz-SignedHeaders=host',
        override: true
    },
    data: 
    [
        {
            ValueUrl:"http://localhost:8000/download/ValueArray1.json",
            GridIDUrl: "http://localhost:8000/download/GridIDArray1.json"
        },
        {
            ValueUrl:"http://localhost:8000/download/ValueArray2.json",
            GridIDUrl: "http://localhost:8000/download/GridIDArray2.json"
        },
        {
            ValueUrl:"http://localhost:8000/download/ValueArray3.json",
            GridIDUrl: "http://localhost:8000/download/GridIDArray3.json"
        },
        {
            ValueUrl:"http://localhost:8000/download/ValueArray4.json",
            GridIDUrl: "http://localhost:8000/download/GridIDArray4.json"
        },
        {
            ValueUrl:"http://localhost:8000/download/ValueArray5.json",
            GridIDUrl: "http://localhost:8000/download/GridIDArray5.json"
        },
        {
            ValueUrl:"http://localhost:8000/download/ValueArray6.json",
            GridIDUrl: "http://localhost:8000/download/GridIDArray6.json"
        }
        ......
    ]
});
console.log(res);
if (res.success) {
    const floodAlgorithm = res.result.object;
    console.log(floodAlgorithm.eid)    
    cache.set('floodShp', floodAlgorithm)
};
```

##### **参数描述：**

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **参数** | | **类型** | **必填** | **取值范围** | **备注** |
| algorithmType | | string | 是 |  | 需填入“FloodForShp” |
| customId | | string | 否 |  | 方案编号，虽是选填项，但建议填写，填写后支持下次通过创建渲染机本地方案号的方式创建淹没(SHP)算法 |
| customData | | string | 否 |  | 无需填写 |
| file | tifURL | string | 是 |  | 可访问的tif文件在线链接地址或渲染机本地路径，本地路径格式为：D:\\SHP4\\data\\test0720\\DEM.tif |
| shpURL | string | 是 |  | 可访问的shp文件在线链接地址或渲染机本地路径，路径格式同上 |
| shxURL | string | 是 |  | 可访问的shx文件在线链接地址或渲染机本地路径，路径格式同上 |
| prjURL | string | 是 |  | 可访问的prj文件在线链接地址或渲染机本地路径，路径格式同上 |
| dbfURL | string | 是 |  | 可访问的dbf文件在线链接地址或渲染机本地路径，路径格式同上 |
| override | boolean | 是 |  | 需要创建新方案或对已有方案进行覆盖时填true，只是读已有方案数据填false |
| data | ValueUrl | string | 是 |  | 对应时序下各网格的水深数据的HTTP协议格式的URL链接 |
| GridIDUrl | string | 是 |  | 对应时序下各网格的ID数组的HTTP协议格式的URL链接 |

### 更新淹没(SHP)算法（id: 711）

#### 更新已经创建过的淹没(SHP)算法

```javascript
let floodShpTest = cache.get('floodShp');
const res = await floodShpTest.UpdateAlgorithm({
    algorithmType: 'FloodForShp',
    customId: 'test01',
    customData: '',
    file: {
        tifURL: 'http://s3-cn-sh2.ufileos.com/plugin-public/DEM.tif?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=TOKEN_5452b067-9c2b-4c1a-b3be-ca7cc2617e80%2F20230728%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20230728T025106Z&X-Amz-Expires=3600&X-Amz-Signature=2122a76d403b6b0f4938a0c2b7f4cab757e7802b00b55b6f088592c26a239a48&X-Amz-SignedHeaders=host',
        shpURL: 'http://s3-cn-sh2.ufileos.com/plugin-public/Grid.shp?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=TOKEN_5452b067-9c2b-4c1a-b3be-ca7cc2617e80%2F20230728%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20230728T025106Z&X-Amz-Expires=3600&X-Amz-Signature=3ab5ae6cf1d0e11dc06ecd58e3ad64acee07a41ce3319f82df2c6af5ba0cd2bc&X-Amz-SignedHeaders=host',
        shxURL: 'http://s3-cn-sh2.ufileos.com/plugin-public/Grid.shx?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=TOKEN_5452b067-9c2b-4c1a-b3be-ca7cc2617e80%2F20230728%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20230728T025106Z&X-Amz-Expires=3600&X-Amz-Signature=37470987ef9b649c59986c1d1bf5a59f756ee7d2138bef1cb84d02e121c93807&X-Amz-SignedHeaders=host',
        prjURL: 'http://s3-cn-sh2.ufileos.com/plugin-public/Grid.prj?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=TOKEN_5452b067-9c2b-4c1a-b3be-ca7cc2617e80%2F20230728%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20230728T025106Z&X-Amz-Expires=3600&X-Amz-Signature=3aacbaeaa0c5cebdd2c4fbd34be00b6446b3215923ca72f1de979bad78533ff6&X-Amz-SignedHeaders=host',
        dbfURL: 'http://s3-cn-sh2.ufileos.com/plugin-public/Grid.dbf?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=TOKEN_5452b067-9c2b-4c1a-b3be-ca7cc2617e80%2F20230728%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20230728T025106Z&X-Amz-Expires=3600&X-Amz-Signature=14356ce213c82923389520050812a6ec5e4ec67923b08cdc9f25b6650a5cc3ad&X-Amz-SignedHeaders=host',
        override: true
    },
    data: 
    [
        {
            valueArray: [1.1,1.2,1.3,1.4,1.5,1.6,1.7,1.8,1.9,2,2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,3,3.1,3.2,3.3,3.4],
            gridIdArray: [22,30,55,59,60,62,79,152,190,202,204,241,264,276,277,317,328,331,332,336,345,346,361,391]
        },
        {
            valueArray: [5.1,5.2,5.3,5.4,5.5,5.6,5.7,5.8,5.9,6,6.1,6.2,6.3,6.4,6.5,6.6,6.7,6.8,6.9,7,7.1,7.2,7.3,7.4],
            gridIdArray: [22,30,55,59,60,62,79,152,190,202,204,241,264,276,277,317,328,331,332,336,345,346,361,391]
        },
        {
             valueArray: [2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,3,3.1,3.2,3.3,3.4,3.5,3.6,3.7,3.8,3.9,4,4.1,4.2,4.3,4.4],
             gridIdArray: [23,31,56,60,61,63,80,153,191,203,205,242,265,277,278,318,329,332,333,337,346,347,362,392]
        },
        {
             valueArray: [5.1,5.2,5.3,5.4,5.5,5.6,5.7,5.8,5.9,6,6.1,6.2,6.3,6.4,6.5,6.6,6.7,6.8,6.9,7,7.1,7.2,7.3,7.4],
             gridIdArray: [23,31,56,60,61,63,80,153,191,203,205,242,265,277,278,318,329,332,333,337,346,347,362,392]
        }
    ]
});
console.log(res);
```

**参数描述：**

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **参数** | | **类型** | **必填** | **取值范围** | **备注** |
| algorithmType | | string | 是 |  | 需填入“FloodForShp” |
| customId | | string | 否 |  | 方案编号，虽是选填项，但建议填写，填写后支持下次通过创建渲染机本地方案号的方式创建淹没(SHP)算法 |
| customData | | string | 否 |  | 无需填写 |
| file | tifURL | string | 是 |  | 可访问的tif文件在线链接地址（注意：需和第一次创建用到的基底文件保持一致） |
| shpURL | string | 是 |  | 可访问的shp文件在线链接地址（注意：需和第一次创建用到的基底文件保持一致） |
| shxURL | string | 是 |  | 可访问的shx文件在线链接地址（注意：需和第一次创建用到的基底文件保持一致） |
| prjURL | string | 是 |  | 可访问的prj文件在线链接地址（注意：需和第一次创建用到的基底文件保持一致） |
| dbfURL | string | 是 |  | 可访问的dbf文件在线链接地址（注意：需和第一次创建用到的基底文件保持一致） |
| override | boolean | 是 | true | 覆盖之前的算法数据 |
| data | valueArray | array | 是 |  | 对应时序下各网格的水深数组，数值需和网格ID对齐 |
| gridIdArray | array | 是 |  | 对应时序下各网格的ID数组 |

**注意事项：**

● 上述更新淹没算法，只适用“在线链接方式实”创建的淹没算法，其他方式创建的淹没算法，无法使用此功能去更新；

### 运行淹没(SHP)算法（id: 713）

#### 运行淹没(SHP)算法的热力效果

```javascript
let floodShpTest = cache.get('floodShp');
let heatMapMaterial = cache.get('heatMapMaterial');
let colorCadObj = cache.get('colorCadObj');
const res = await floodShpTest.RunAlgorithm({
	offset: [0, 0, 0],
  	scale: [1, 1],
  	rotation: 0,
  	materialEId: heatMapMaterial.eid, //填入热力材质对象的EID
  	colorPointEId: colorCadObj.eid, //填入色卡对象的EID
  	index: 1,
  	minIndex: 0, //默认填0即可
  	maxIndex: 0, //默认填0即可
  	speed: 2,
  	status: true,
  	reset: false
});
console.log(res);
```

**参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| offset | array | 是 | [0, 0, 0] | 淹没(SHP)算法效果的三轴偏移量，默认为[0, 0, 0]，单位m |
| scale | array | 是 | [1, 1] | 淹没(SHP)算法效果的缩放比例，默认为[1, 1] |
| rotation | float | 是 |  | 淹没(SHP)算法效果的旋转角度，默认为0 |
| materialEId | string | 是 |  | 热力材质的EID |
| colorPointEId | string | 是 |  | 色卡的EID |
| index | int | 是 | 整数 | 起始播放时序号，默认为1，帧数从1开始 |
| minIndex | int | 否 | 整数 | 指定时序段的起始帧，默认为0 |
| maxIndex | int | 否 | 整数 | 指定时序段的终止帧，默认为0 |
| speed | float | 是 | 正整数 | 每个时序播放的时长，单位: 秒，范围在1-8，最快1秒一个时序（设置小于1也是1秒），最慢8秒一个时序（设置大于8也是8） |
| status | boolean | 是 |  | true为播放，false为暂停 |
| reset | boolean | 是 |  | 是否重置当前应用数据，覆盖为true，反之false，默认false |

**注意事项：**

● 关于"minIndex"和"maxIndex"设定的注意事项：

① 当"minIndex"和"maxIndex"均不为0时，

"minIndex"小于"maxIndex"，则会读取这个时序段，进行渲染；

"minIndex"等于"maxIndex"，则会播放这一帧的数据；

"minIndex"大于"maxIndex"，则会报错；

② 如若都为0，则用"index"所填的数值为起始时序进行渲染

● 关于"reset"设定的注意事项：

一般在播放过程中切换材质和热力效果时，设定true；

true：不影响当前算法播放流程, 通过色卡\材质的改动在播放期间修改显示效果；

false：重新播放, 根据index或范围帧, 开始或暂停；

#### 运行淹没(SHP)算法的真实水体效果

```javascript
let floodShpTest = cache.get('floodShp');
let heatMapMaterial = cache.get('heatMapMaterial');
let colorCadObj = cache.get('colorCadObj');
const res = await floodShpTest.RunAlgorithm({
	offset: [0, 0, 0],
  	scale: [1, 1],
  	rotation: 0,
  	materialEId: heatMapMaterial.eid, //填入真实水体材质对象的EID
  	colorPointEId: '', 
  	index: 1,
  	minIndex: 0, //默认填0即可
  	maxIndex: 0, //默认填0即可
  	speed: 2,
  	status: true,
  	reset: false
});
console.log(res);
```

**参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| offset | array | 是 | [0, 0, 0] | 淹没(SHP)算法效果的三轴偏移量，默认为[0, 0, 0]，单位m |
| scale | array | 是 | [1, 1] | 淹没(SHP)算法效果的缩放比例，默认为[1, 1] |
| rotation | float | 是 |  | 淹没(SHP)算法效果的旋转角度，默认为0 |
| materialEId | string | 是 |  | 热力材质的EID |
| colorPointEId | string | 否 |  | 无需填写 |
| index | int | 是 | 整数 | 起始播放时序号，默认为1，帧数从1开始 |
| minIndex | int | 否 | 整数 | 指定时序段的起始帧，默认为0 |
| maxIndex | int | 否 | 整数 | 指定时序段的终止帧，默认为0 |
| speed | float | 是 | 正整数 | 每个时序播放的时长，单位: 秒，范围在1-8，最快1秒一个时序（设置小于1也是1秒），最慢8秒一个时序（设置大于8也是8） |
| status | boolean | 是 |  | true为播放，false为暂停 |
| reset | boolean | 是 |  | 是否重置当前应用数据，覆盖为true，反之false，默认false |

同淹没(SHP)算法运行热力效果的注意事项；

### 编辑淹没(SHP)算法数据（id: 717）

#### 增加数据

```javascript
let floodShpTest = cache.get('floodShp');
const res = await floodShpTest.AddAlgorithmData({
    data: {
        valueArray: [1.1,1.2,1.3,1.4,1.5,1.6,1.7,1.8,1.9,2,2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,3,3.1,3.2,3.3,3.4],
        gridIdArray: [22,30,55,59,60,62,79,152,190,202,204,241,264,276,277,317,328,331,332,336,345,346,361,391]
    }
});
console.log(res);
```

**参数描述：**

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **参数** | | **类型** | **必填** | **取值范围** | **备注** |
| data | valueArray | array | 是 |  | 添加的一组时序网格的水深数组，数值需和网格ID对齐 |
| gridIdArray | array | 是 |  | 对应时序下各网格的ID数组 |

**注意事项：**

● 目前只能每次增加一组时序数据；

● 增加的数据自动添加到当前所有时序数据队列的最后；

#### 更新数据

```javascript
let floodShpTest = cache.get('floodShp');
const res = await floodShpTest.UpdateAlgorithmData({
    index: 1,
    data: {
        valueArray: [1.1,1.2,1.3,1.4,1.5,1.6,1.7,1.8,1.9,2,2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,3,3.1,3.2,3.3,3.4],
        gridIdArray: [23,31,56,60,61,63,80,153,191,203,205,242,265,277,278,318,329,332,333,337,346,347,362,392],
    }
});
console.log(res);
```

**参数描述：**

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **参数** | | **类型** | **必填** | **取值范围** | **备注** |
| index | | int | 是 |  | 需要更新数据的目标时序帧 |
| data | valueArray | array | 是 |  | 需更新的时序网格的水深数组，数值需和网格ID对齐 |
| gridIdArray | array | 是 |  | 对应时序下各网格的ID数组 |

**注意事项：**

● 目前只能每次对一组指定时序数据进行修改保存；

● index的数值不能小于0，且不能大于实际帧数的上限，否则会报错；

#### 删除数据

```javascript
let floodShpTest = cache.get('floodShp');
const res = await floodShpTest.DeleteAlgorithmData({
	index: 1
});
console.log(res);
```

**参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| index | int | 是 |  | 需要删除的目标时序帧 |

**注意事项：**

● 目前只能每次删除一组时序数据，无法进行批量删除，如果要进行全部数据删除，可以把“index”设置为0；

● index的数值不能小于0，且不能大于实际帧数的上限，否则会报错；

#### 获取当前算法中的数据

```javascript
let floodShpTest = cache.get('floodShp');
const res = await floodShpTest.GetAlgorithmData({
	index: 1 //index等于0, 获取该算法全部帧数据；index在有效范围内, 获取对应的帧数据；index小于0或大于数据个数时, 调用失败
});
console.log(res);
```

**参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| index | int | 是 |  | 需要查询的目标时序帧 |

**注意事项：**

● 目前只能每次查询一组时序数据，无法进行批量查询，如果要进行全部数据查询，可以把“index”设置为0；

● index的数值不能小于0，且不能大于实际帧数的上限，否则会报错；

### 显隐控制淹没(SHP)算法（id: 715）

#### 显隐控制淹没(SHP)算法渲染效果

```javascript
let floodShpTest = cache.get('floodShp');
const res = await floodShpTest.ShowAlgorithm({
	isVisible: true
});
console.log(res);
```

**参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| isVisible | boolean | 是 |  | true为显示，false为隐藏 |

### 删除淹没(SHP)算法（id: 716）

#### 删除淹没(SHP)算法

```javascript
let floodShpTest = cache.get('floodShp');
const res = await floodShpTest.DeleteAlgorithm({
	force: true //true为删除算法的同时，一并删除之前创建过算法的方案文件夹，false为删除算法的同时，不删除之前创建过算法的方案文件夹
});
console.log(res);
```

**参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| force | boolean | 是 |  | true为删除算法的同时，一并删除之前创建过的算法方案文件夹；false为删除算法的同时，不删除之前创建过的算法方案文件夹 |

## 流场(SHP)算法功能

### 创建流场(SHP)算法（id: 721）

#### 在线链接方式实时数据创建流场(SHP)算法

```javascript
const res = await App.WIM.Flood.CreateAlgorithm({
    algorithmType: 'Flow',
    customId: 'test01',
    customData: '',
    file: {
        tifURL: 'http://s3-cn-sh2.ufileos.com/plugin-public/DEM.tif?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=TOKEN_5452b067-9c2b-4c1a-b3be-ca7cc2617e80%2F20230728%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20230728T025106Z&X-Amz-Expires=3600&X-Amz-Signature=2122a76d403b6b0f4938a0c2b7f4cab757e7802b00b55b6f088592c26a239a48&X-Amz-SignedHeaders=host',
        shpURL: 'http://s3-cn-sh2.ufileos.com/plugin-public/Grid.shp?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=TOKEN_5452b067-9c2b-4c1a-b3be-ca7cc2617e80%2F20230728%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20230728T025106Z&X-Amz-Expires=3600&X-Amz-Signature=3ab5ae6cf1d0e11dc06ecd58e3ad64acee07a41ce3319f82df2c6af5ba0cd2bc&X-Amz-SignedHeaders=host',
        shxURL: 'http://s3-cn-sh2.ufileos.com/plugin-public/Grid.shx?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=TOKEN_5452b067-9c2b-4c1a-b3be-ca7cc2617e80%2F20230728%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20230728T025106Z&X-Amz-Expires=3600&X-Amz-Signature=37470987ef9b649c59986c1d1bf5a59f756ee7d2138bef1cb84d02e121c93807&X-Amz-SignedHeaders=host',
        prjURL: 'http://s3-cn-sh2.ufileos.com/plugin-public/Grid.prj?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=TOKEN_5452b067-9c2b-4c1a-b3be-ca7cc2617e80%2F20230728%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20230728T025106Z&X-Amz-Expires=3600&X-Amz-Signature=3aacbaeaa0c5cebdd2c4fbd34be00b6446b3215923ca72f1de979bad78533ff6&X-Amz-SignedHeaders=host',
        dbfURL: 'http://s3-cn-sh2.ufileos.com/plugin-public/Grid.dbf?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=TOKEN_5452b067-9c2b-4c1a-b3be-ca7cc2617e80%2F20230728%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20230728T025106Z&X-Amz-Expires=3600&X-Amz-Signature=14356ce213c82923389520050812a6ec5e4ec67923b08cdc9f25b6650a5cc3ad&X-Amz-SignedHeaders=host',
        override: true
    },
    data: 
    [
        {
            indexArray: [23,31,56,60,61,63,80,153,191,203,205,242,265,277,278,318,329,332,333,337,346,347,362,392],
            valueUArray: [2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,3,3.1,3.2,3.3,3.4,3.5,3.6,3.7,3.8,3.9,4,4.1,4.2,4.3,4.4],      
            valueVArray: [1.1,1.2,1.3,1.4,1.5,1.6,1.7,1.8,1.9,2,2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,3,3.1,3.2,3.3,3.4]
        },
        {
            indexArray: [23,31,56,60,61,63,80,153,191,203,205,242,265,277,278,318,329,332,333,337,346,347,362,392],
            valueUArray: [5.1,5.2,5.3,5.4,5.5,5.6,5.7,5.8,5.9,6,6.1,6.2,6.3,6.4,6.5,6.6,6.7,6.8,6.9,7,7.1,7.2,7.3,7.4,7.5],      
            valueVArray: [5.1,5.2,5.3,5.4,5.5,5.6,5.7,5.8,5.9,6,6.1,6.2,6.3,6.4,6.5,6.6,6.7,6.8,6.9,7,7.1,7.2,7.3,7.4]
        },
        {
            indexArray: [23,31,56,60,61,63,80,153,191,203,205,242,265,277,278,318,329,332,333,337,346,347,362,392],
            valueUArray: [2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,3,3.1,3.2,3.3,3.4,3.5,3.6,3.7,3.8,3.9,4,4.1,4.2,4.3,4.4],
            valueVArray: [1.1,1.2,1.3,1.4,1.5,1.6,1.7,1.8,1.9,2,2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,3,3.1,3.2,3.3,3.4]
        },
        {
            indexArray: [23,31,56,60,61,63,80,153,191,203,205,242,265,277,278,318,329,332,333,337,346,347,362,392],
            valueUArray: [5.1,5.2,5.3,5.4,5.5,5.6,5.7,5.8,5.9,6,6.1,6.2,6.3,6.4,6.5,6.6,6.7,6.8,6.9,7,7.1,7.2,7.3,7.4,7.5],
            valueVArray: [5.1,5.2,5.3,5.4,5.5,5.6,5.7,5.8,5.9,6,6.1,6.2,6.3,6.4,6.5,6.6,6.7,6.8,6.9,7,7.1,7.2,7.3,7.4]
        },
        {
            indexArray: [23,31,56,60,61,63,80,153,191,203,205,242,265,277,278,318,329,332,333,337,346,347,362,392],
            valueUArray: [2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,3,3.1,3.2,3.3,3.4,3.5,3.6,3.7,3.8,3.9,4,4.1,4.2,4.3,4.4],
            valueVArray: [1.1,1.2,1.3,1.4,1.5,1.6,1.7,1.8,1.9,2,2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,3,3.1,3.2,3.3,3.4]
        }    
    ]
});
console.log(res);
if (res.success) {
    const FlowAlgorithm = res.result.object;
    console.log(FlowAlgorithm.eid)    
    cache.set('flowShp', FlowAlgorithm)
};
```

**参数描述：**

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **参数** | | **类型** | **必填** | **取值范围** | **备注** |
| algorithmType | | string | 是 |  | 需填入“Flow” |
| customId | | string | 否 |  | 方案编号，虽是选填项，但建议填写，填写后支持下次通过创建渲染机本地方案号的方式创建流场(SHP)算法 |
| customData | | string | 否 |  | 无需填写 |
| file | tifURL | string | 是 |  | 可访问的tif文件在线链接地址 |
| shpURL | string | 是 |  | 可访问的shp文件在线链接地址 |
| shxURL | string | 是 |  | 可访问的shx文件在线链接地址 |
| prjURL | string | 是 |  | 可访问的prj文件在线链接地址 |
| dbfURL | string | 是 |  | 可访问的dbf文件在线链接地址 |
| override | boolean | 是 |  | 需要创建新方案或对已有方案进行覆盖时填true，只是读已有方案数据填false |
| data | indexArray | array | 是 |  | 对应时序下各流场网格的ID数组 |
| valueUArray | array | 是 |  | 对应时序下各网格的正北流速值数组，个数需和ID数组对齐 |
| valueVArray | array | 是 |  | 对应时序下各网格的正东流速值数组，个数需和ID数组对齐 |

**注意事项：**

● 流场(SHP)算法创建成功后，会返回一个算法EID，供后续运行算法使用，目前所有EID不会自动保存在本地，每次打开场景重新创建后会自动改变；

● 当"customId"不为空时，流场(SHP)算法创建完成后会在渲染机的以下目录地址自动生成相同命名的文件夹，文件夹中包含了下载的基底文件和时序数据；

项目名称\content\WimData\Flow\和"customId"同名的方案号

[{"id":441,"name":"流场算法创建路径","url":"/profile/upload/2025/11/28/流场算法创建路径\_20251128152249A043.png","type":2,"raw":{"id":441,"fileName":"流场算法创建路径.png","path":"/profile/upload/2025/11/28/流场算法创建路径\_20251128152249A043.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2025-11-28T15:22:49","createdBy":"admin","updatedAt":"2025-11-28T15:22:49","updatedBy":"admin"}}]

以上图为例，“DK15\_SJ202307130004”为项目名称，“test01”就是"customId"。

这里和淹没及水面驱动、热力映射不同的是，“WimData”下的文件夹是“Flow”，这点需要注意。

● 当"customId"为空时，流场(SHP)算法创建完成后会在渲染机的以下目录地址自动生成以“default”为命名的文件夹，文件夹中包含了下载的基底文件和时序数据；

#### 渲染机本地的方案号的方式创建流场(SHP)算法

```javascript
const jsondata = {
    "apiClassName": "FloodAPI",
    "apiFuncName": "CreateAlgorithm",
    "args":
    {
        "algorithmType": "Flow",
        "customId": "test01",
        "customData": "",
        "file":
        {
            "tifURL": "",
            "shpURL": "",
            "shxURL": "",
            "prjURL": "",
            "dbfURL": "",
            "timesTifURLArray": [],
            "override": "false"
        },
        "data": []
    }
};
const res = await App.Customize.RunCustomizeApi(jsondata);
console.log(res);
```

**参数描述:**

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **参数** | | **类型** | **必填** | **取值范围** | **备注** |
| algorithmType | | string | 是 |  | 需填入“Flow” |
| customId | | string | 是 |  | 渲染机本地指定目录下的文件夹名称 |
| customData | | string | 否 |  | 无需填写 |
| file | tifURL | string | 否 |  | 可访问的tif文件在线链接地址，无需填写 |
| shpURL | string | 否 |  | 可访问的shp文件在线链接地址，无需填写 |
| shxURL | string | 否 |  | 可访问的shx文件在线链接地址，无需填写 |
| prjURL | string | 否 |  | 可访问的prj文件在线链接地址，无需填写 |
| dbfURL | string | 否 |  | 可访问的dbf文件在线链接地址，无需填写 |
| override | boolean | 是 |  | 填写“false”即可 |
| data | | array | 否 |  | 无需填写 |

**注意事项：**

● 流场(SHP)算法创建成功后，会返回一个算法EID，供后续运行算法使用，目前所有EID不会自动保存在本地，每次打开场景重新创建后会自动改变；

● 要使用渲染机本地方案号的方式创建算法，需要事先在指定路径下创建和“customId”相同的文件夹，如下图所示：

项目名称\content\WimData\Flow\和"customId"同名的方案号

[{"id":441,"name":"流场算法创建路径","url":"/profile/upload/2025/11/28/流场算法创建路径\_20251128152249A043.png","type":2,"raw":{"id":441,"fileName":"流场算法创建路径.png","path":"/profile/upload/2025/11/28/流场算法创建路径\_20251128152249A043.png","type":2,"used":0,"usedLocation":"流场(SHP)算法功能 -> 创建流场(SHP)算法","deleted":0,"createdAt":"2025-11-28T15:22:49","createdBy":"admin","updatedAt":"2025-11-28T15:22:49","updatedBy":"admin"}}]

● 方案文件夹下的内容需满足两点

① 流场(SHP)算法用的基底文件：包含tif和shp

② 流场(SHP)算法用的各时序的网格编号及正北流速值、正东流速值

[{"id":442,"name":"流场算法创建数据","url":"/profile/upload/2025/11/28/流场算法创建数据\_20251128152249A044.png","type":2,"raw":{"id":442,"fileName":"流场算法创建数据.png","path":"/profile/upload/2025/11/28/流场算法创建数据\_20251128152249A044.png","type":2,"used":0,"usedLocation":null,"deleted":0,"createdAt":"2025-11-28T15:22:49","createdBy":"admin","updatedAt":"2025-11-28T15:22:49","updatedBy":"admin"}}]

"IndexArray+时序index"的示例数据：

```javascript
{
    "IndexArray": [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40]
}
```

"ValueUArray+时序index"的示例数据：

```javascript
{
    "ValueUArray": [5.2, 1.1, 8.5, 2.5, 9.9, 0.7, 0.7, 1.3, 9.0, 0.6, 0.2, 2.6, 6.1, 5.0, 1.9, 9.1, 4.2, 2.4, 2.6, 9.1, 2.7, 5.5, 8.0, 7.7, 7.1, 8.4, 5.8, 6.0, 3.4, 6.1, 0.8, 1.6, 7.1, 2.8, 7.0, 1.8, 1.8, 4.1, 9.4, 8.6]
}
```

"ValueVArray+时序index"的示例数据：

```javascript
{
    "ValueVArray": [5.2, 1.1, 8.5, 2.5, 9.9, 0.7, 0.7, 1.3, 9.0, 0.6, 0.2, 2.6, 6.1, 5.0, 1.9, 9.1, 4.2, 2.4, 2.6, 9.1, 2.7, 5.5, 8.0, 7.7, 7.1, 8.4, 5.8, 6.0, 3.4, 6.1, 0.8, 1.6, 7.1, 2.8, 7.0, 1.8, 1.8, 4.1, 9.4, 8.6]
}
```

#### 使用http协议数据创建流场(SHP)算法

```javascript
const res = await App.WIM.Flood.CreateAlgorithm({
    algorithmType: 'Flow',
    customId: 'test01',
    customData: '',
    file: {
        tifURL: 'http://s3-cn-sh2.ufileos.com/plugin-public/DEM.tif?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=TOKEN_5452b067-9c2b-4c1a-b3be-ca7cc2617e80%2F20230728%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20230728T025106Z&X-Amz-Expires=3600&X-Amz-Signature=2122a76d403b6b0f4938a0c2b7f4cab757e7802b00b55b6f088592c26a239a48&X-Amz-SignedHeaders=host',
        shpURL: 'http://s3-cn-sh2.ufileos.com/plugin-public/Grid.shp?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=TOKEN_5452b067-9c2b-4c1a-b3be-ca7cc2617e80%2F20230728%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20230728T025106Z&X-Amz-Expires=3600&X-Amz-Signature=3ab5ae6cf1d0e11dc06ecd58e3ad64acee07a41ce3319f82df2c6af5ba0cd2bc&X-Amz-SignedHeaders=host',
        shxURL: 'http://s3-cn-sh2.ufileos.com/plugin-public/Grid.shx?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=TOKEN_5452b067-9c2b-4c1a-b3be-ca7cc2617e80%2F20230728%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20230728T025106Z&X-Amz-Expires=3600&X-Amz-Signature=37470987ef9b649c59986c1d1bf5a59f756ee7d2138bef1cb84d02e121c93807&X-Amz-SignedHeaders=host',
        prjURL: 'http://s3-cn-sh2.ufileos.com/plugin-public/Grid.prj?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=TOKEN_5452b067-9c2b-4c1a-b3be-ca7cc2617e80%2F20230728%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20230728T025106Z&X-Amz-Expires=3600&X-Amz-Signature=3aacbaeaa0c5cebdd2c4fbd34be00b6446b3215923ca72f1de979bad78533ff6&X-Amz-SignedHeaders=host',
        dbfURL: 'http://s3-cn-sh2.ufileos.com/plugin-public/Grid.dbf?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=TOKEN_5452b067-9c2b-4c1a-b3be-ca7cc2617e80%2F20230728%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20230728T025106Z&X-Amz-Expires=3600&X-Amz-Signature=14356ce213c82923389520050812a6ec5e4ec67923b08cdc9f25b6650a5cc3ad&X-Amz-SignedHeaders=host',
        override: true
    },
    data: 
    [
        {
            IndexUrl: "",
            ValueUUrl: "",      
            ValueVUrl: ""
        },
        {
            IndexUrl: "",
            ValueUUrl: "",      
            ValueVUrl: ""
        },
        {
            IndexUrl: "",
            ValueUUrl: "",      
            ValueVUrl: ""
        },
        {
            IndexUrl: "",
            ValueUUrl: "",      
            ValueVUrl: ""
        },
        {
            IndexUrl: "",
            ValueUUrl: "",      
            ValueVUrl: ""
        }    
    ]
});
console.log(res);
if (res.success) {
    const FlowAlgorithm = res.result.object;
    console.log(FlowAlgorithm.eid)    
    cache.set('flowShp', FlowAlgorithm)
};
```

**参数描述：**

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **参数** | | **类型** | **必填** | **取值范围** | **备注** |
| algorithmType | | string | 是 |  | 需填入“Flow” |
| customId | | string | 否 |  | 方案编号，虽是选填项，但建议填写，填写后支持下次通过创建渲染机本地方案号的方式创建流场(SHP)算法 |
| customData | | string | 否 |  | 无需填写 |
| file | tifURL | string | 是 |  | 可访问的tif文件在线链接地址或渲染机本地路径，本地路径格式为：D:\\SHP4\\data\\test0720\\DEM.tif |
| shpURL | string | 是 |  | 可访问的shp文件在线链接地址或渲染机本地路径，路径格式同上 |
| shxURL | string | 是 |  | 可访问的shx文件在线链接地址或渲染机本地路径，路径格式同上 |
| prjURL | string | 是 |  | 可访问的prj文件在线链接地址或渲染机本地路径，路径格式同上 |
| dbfURL | string | 是 |  | 可访问的dbf文件在线链接地址或渲染机本地路径，路径格式同上 |
| override | boolean | 是 |  | 需要创建新方案或对已有方案进行覆盖时填true，只是读已有方案数据填false |
| data | ValueUrl | string | 是 |  | 对应时序下各网格的水深数据的HTTP协议格式的URL链接 |
| GridIDUrl | string | 是 |  | 对应时序下各网格的ID数组的HTTP协议格式的URL链接 |

### 更新流场(SHP)算法（id: 727）

#### 更新流场(SHP)算法

```javascript
let flowShpTest = cache.get('flowShp');
const res = await flowShpTest.UpdateAlgorithm({
    algorithmType: 'Flow',
    customId: 'test01',
    customData: '',
    file: {
        tifURL: 'http://s3-cn-sh2.ufileos.com/plugin-public/DEM.tif?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=TOKEN_5452b067-9c2b-4c1a-b3be-ca7cc2617e80%2F20230728%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20230728T025106Z&X-Amz-Expires=3600&X-Amz-Signature=2122a76d403b6b0f4938a0c2b7f4cab757e7802b00b55b6f088592c26a239a48&X-Amz-SignedHeaders=host',
        shpURL: 'http://s3-cn-sh2.ufileos.com/plugin-public/Grid.shp?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=TOKEN_5452b067-9c2b-4c1a-b3be-ca7cc2617e80%2F20230728%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20230728T025106Z&X-Amz-Expires=3600&X-Amz-Signature=3ab5ae6cf1d0e11dc06ecd58e3ad64acee07a41ce3319f82df2c6af5ba0cd2bc&X-Amz-SignedHeaders=host',
        shxURL: 'http://s3-cn-sh2.ufileos.com/plugin-public/Grid.shx?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=TOKEN_5452b067-9c2b-4c1a-b3be-ca7cc2617e80%2F20230728%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20230728T025106Z&X-Amz-Expires=3600&X-Amz-Signature=37470987ef9b649c59986c1d1bf5a59f756ee7d2138bef1cb84d02e121c93807&X-Amz-SignedHeaders=host',
        prjURL: 'http://s3-cn-sh2.ufileos.com/plugin-public/Grid.prj?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=TOKEN_5452b067-9c2b-4c1a-b3be-ca7cc2617e80%2F20230728%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20230728T025106Z&X-Amz-Expires=3600&X-Amz-Signature=3aacbaeaa0c5cebdd2c4fbd34be00b6446b3215923ca72f1de979bad78533ff6&X-Amz-SignedHeaders=host',
        dbfURL: 'http://s3-cn-sh2.ufileos.com/plugin-public/Grid.dbf?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=TOKEN_5452b067-9c2b-4c1a-b3be-ca7cc2617e80%2F20230728%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20230728T025106Z&X-Amz-Expires=3600&X-Amz-Signature=14356ce213c82923389520050812a6ec5e4ec67923b08cdc9f25b6650a5cc3ad&X-Amz-SignedHeaders=host',
        override: true
    },
    data: 
    [
        {
            indexArray: [23,31,56,60,61,63,80,153,191,203,205,242,265,277,278,318,329,332,333,337,346,347,362,392],
            valueUArray: [2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,3,3.1,3.2,3.3,3.4,3.5,3.6,3.7,3.8,3.9,4,4.1,4.2,4.3,4.4],      
            valueVArray: [1.1,1.2,1.3,1.4,1.5,1.6,1.7,1.8,1.9,2,2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,3,3.1,3.2,3.3,3.4]
        },
        {
            indexArray: [23,31,56,60,61,63,80,153,191,203,205,242,265,277,278,318,329,332,333,337,346,347,362,392],
            valueUArray: [5.1,5.2,5.3,5.4,5.5,5.6,5.7,5.8,5.9,6,6.1,6.2,6.3,6.4,6.5,6.6,6.7,6.8,6.9,7,7.1,7.2,7.3,7.4,7.5],      
            valueVArray: [5.1,5.2,5.3,5.4,5.5,5.6,5.7,5.8,5.9,6,6.1,6.2,6.3,6.4,6.5,6.6,6.7,6.8,6.9,7,7.1,7.2,7.3,7.4]
        },
        {
            indexArray: [23,31,56,60,61,63,80,153,191,203,205,242,265,277,278,318,329,332,333,337,346,347,362,392],
            valueUArray: [2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,3,3.1,3.2,3.3,3.4,3.5,3.6,3.7,3.8,3.9,4,4.1,4.2,4.3,4.4],
            valueVArray: [1.1,1.2,1.3,1.4,1.5,1.6,1.7,1.8,1.9,2,2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,3,3.1,3.2,3.3,3.4]
        },
        {
            indexArray: [23,31,56,60,61,63,80,153,191,203,205,242,265,277,278,318,329,332,333,337,346,347,362,392],
            valueUArray: [5.1,5.2,5.3,5.4,5.5,5.6,5.7,5.8,5.9,6,6.1,6.2,6.3,6.4,6.5,6.6,6.7,6.8,6.9,7,7.1,7.2,7.3,7.4,7.5],
            valueVArray: [5.1,5.2,5.3,5.4,5.5,5.6,5.7,5.8,5.9,6,6.1,6.2,6.3,6.4,6.5,6.6,6.7,6.8,6.9,7,7.1,7.2,7.3,7.4]
        }
    ]
});
console.log(res);
```

**参数描述：**

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **参数** | | **类型** | **必填** | **取值范围** | **备注** |
| algorithmType | | string | 是 |  | 需填入“Flow” |
| customId | | string | 否 |  | 方案编号，虽是选填项，但建议填写，填写后支持下次通过创建渲染机本地方案号的方式创建流场(SHP)算法 |
| customData | | string | 否 |  | 无需填写 |
| file | tifURL | string | 是 |  | 可访问的tif文件在线链接地址 |
| shpURL | string | 是 |  | 可访问的shp文件在线链接地址 |
| shxURL | string | 是 |  | 可访问的shx文件在线链接地址 |
| prjURL | string | 是 |  | 可访问的prj文件在线链接地址 |
| dbfURL | string | 是 |  | 可访问的dbf文件在线链接地址 |
| override | boolean | 是 |  | 需要创建新方案或对已有方案进行覆盖时填true，只是读已有方案数据填false |
| data | indexArray | array | 是 |  | 对应时序下各流场网格的ID数组 |
| valueUArray | array | 是 |  | 对应时序下各网格的正北流速值数组，个数需和ID数组对齐 |
| valueVArray | array | 是 |  | 对应时序下各网格的正东流速值数组，个数需和ID数组对齐 |

### 运行流场(SHP)算法（id: 728）

#### 运行流场(SHP)算法

```javascript
let flowShpTest = cache.get('flowShp');
let flowFieldMaterial = cache.get('flowFieldMaterial');
const res = await flowShpTest.RunAlgorithm({
	offset: [0, 0, 0],
  	scale: [1, 1],
  	rotation: 0,
  	materialEId: flowFieldMaterial.eid, //对应创建材质对象的EID
  	colorPointEId: '', //对应材质对象的EID
  	index: 1,
  	minIndex: 0, //默认填0即可
  	maxIndex: 0, //默认填0即可
  	speed: 2,
  	status: true,
  	reset: false
});
console.log(res);
```

**参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| offset | array | 是 | [0, 0, 0] | 流场(SHP)算法效果的三轴偏移量，默认为[0, 0, 0]，单位m |
| scale | array | 是 | [1, 1] | 流场(SHP)算法效果的缩放比例，默认为[1, 1] |
| rotation | float | 是 |  | 流场(SHP)算法效果的旋转角度，默认为0 |
| materialEId | string | 是 |  | 流场材质的EID |
| colorPointEId | string | 否 |  | 流场无需热力材质，因此无需填写 |
| index | int | 是 | 整数 | 起始播放时序号，默认为1，帧数从1开始 |
| minIndex | int | 否 | 整数 | 指定时序段的起始帧，默认为0 |
| maxIndex | int | 否 | 整数 | 指定时序段的终止帧，默认为0 |
| speed | float | 是 | 正整数 | 每个时序播放的时长，单位: 秒，范围在1-8，最快1秒一个时序（设置小于1也是1秒），最慢8秒一个时序（设置大于8也是8） |
| status | boolean | 是 |  | true为播放，false为暂停 |
| reset | boolean | 是 |  | 是否重置当前应用数据，覆盖为true，反之false，默认false |

**注意事项：**

● 流场暂时只是对单一帧进行播放，有过渡需求则需调研可行性；

● 后续可能会开放接入热力色卡，驱动流场颜色改变；

### 编辑流场(SHP)算法数据（id: 729）

#### 增加数据

```javascript
let flowShpTest = cache.get('flowShp');
const res = await flowShpTest.AddAlgorithmData({
    data: {
            indexArray: [23,31,56,60,61,63,80,153,191,203,205,242,265,277,278,318,329,332,333,337,346,347,362,392],
            valueUArray: [2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,3,3.1,3.2,3.3,3.4,3.5,3.6,3.7,3.8,3.9,4,4.1,4.2,4.3,4.4],      
            valueVArray: [1.1,1.2,1.3,1.4,1.5,1.6,1.7,1.8,1.9,2,2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,3,3.1,3.2,3.3,3.4]
    }	
});
console.log(res);
```

**参数描述：**

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **参数** | | **类型** | **必填** | **取值范围** | **备注** |
| data | indexArray | array | 是 |  | 添加的一组时序流场网格的数组 |
| valueUArray | array | 是 |  | 添加的一组时序网格的正北流速值数组，个数需和ID数组对齐 |
| valueVArray | array | 是 |  | 添加的一组时序网格的正东流速值数组，个数需和ID数组对齐 |

**注意事项：**

● 目前只能每次增加一组时序数据；

● 增加的数据自动添加到当前所有时序数据队列的最后；

#### 更新数据

```javascript
let flowShpTest = cache.get('flowShp');
const res = await flowShpTest.UpdateAlgorithmData({
    index: 4,
    data: {
            indexArray: [23,31,56,60,61,63,80,153,191,203,205,242,265,277,278,318,329,332,333,337,346,347,362,392],
            valueUArray: [2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,3,3.1,3.2,3.3,3.4,3.5,3.6,3.7,3.8,3.9,4,4.1,4.2,4.3,4.4],      
            valueVArray: [1.1,1.2,1.3,1.4,1.5,1.6,1.7,1.8,1.9,2,2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,3,3.1,3.2,3.3,3.4]
    }
});
console.log(res);
```

**参数描述：**

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **参数** | | **类型** | **必填** | **取值范围** | **备注** |
| index | | int | 是 | 正整数 | 需要修改的目标时序 |
| data | indexArray | array | 是 |  | 修改的一组时序流场网格的数组 |
| valueUArray | array | 是 |  | 修改的一组时序网格的正北流速值数组，个数需和ID数组对齐 |
| valueVArray | array | 是 |  | 修改的一组时序网格的正东流速值数组，个数需和ID数组对齐 |

**注意事项：**

● 目前只能每次对一组指定时序数据进行修改保存；

● index的数值不能小于0，且不能大于实际帧数的上限，否则会报错；

#### 删除数据

```javascript
let flowShpTest = cache.get('flowShp');
const res = await flowShpTest.DeleteAlgorithmData({
	index: 1
});
console.log(res);
```

**参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| index | int | 是 |  | 需要删除的目标时序帧 |

**注意事项：**

● 目前只能每次删除一组时序数据，无法进行批量删除，如果要进行全部数据删除，可以把“index”设置为0；

● index的数值不能小于0，且不能大于实际帧数的上限，否则会报错；

#### 获取当前算法中的数据

```javascript
let flowShpTest = cache.get('flowShp');
const res = await flowShpTest.GetAlgorithmData({
	index: 1 //index等于0, 获取该算法全部帧数据；index在有效范围内, 获取对应的帧数据；index小于0或大于数据个数时, 调用失败
});
console.log(res);
```

**参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| index | int | 是 |  | 需要查询的目标时序帧 |

**注意事项：**

● 目前只能每次查询一组时序数据，无法进行批量查询，如果要进行全部数据查询，可以把“index”设置为0；

● index的数值不能小于0，且不能大于实际帧数的上限，否则会报错；

### 显隐控制流场(SHP)算法（id: 730）

#### 显隐控制流场(SHP)算法渲染效果

```javascript
let flowShpTest = cache.get('flowShp');
const res = await flowShpTest.ShowAlgorithm({
	isVisible: true
});
console.log(res);
```

**参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| isVisible | boolean | 是 |  | true为显示，false为隐藏 |

### 删除流场(SHP)算法（id: 731）

#### 删除流场(SHP)算法

```javascript
let flowShpTest = cache.get('flowShp');
const res = await flowShpTest.DeleteAlgorithm({
	force: true //true为删除算法的同时，一并删除之前创建过算法的方案文件夹，false为删除算法的同时，不删除之前创建过算法的方案文件夹
});
console.log(res);
```

**参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| force | boolean | 是 |  | true为删除算法的同时，一并删除之前创建过的算法方案文件夹；false为删除算法的同时，不删除之前创建过的算法方案文件夹 |

## 标准有限元仿真模型数据渲染

### 有限元仿真模型数据初始化渲染（id: 1516）

#### 有限元仿真模型数据初始化渲染

```javascript
const res = await App.WIM.DamCae.LoadDamCaeData({
  uniqueModelName: "",  //有限元仿真模型的ID，可自定义，供后续消费接口使用
  pointsPath: "",  //有限元点数据（dat格式）的本地路径或者内网在线数据
  unitPath: "",  //有限元单元体数据（dat格式）的本地路径或者内网在线数据
  vertexSimValuesPath: "",  //有限元仿真模型的业务属性数据（dat格式）的本地路径或者内网在线数据
  Coord_Type: "Geo",  //中心坐标类型
  Coord: [0, 0, 0],  //有限元中心点在场景中的三轴坐标
  caeModelSimParams: {
    pointSimValueColumnIndex: 0,  //需要呈现当前有限元数据"vertexSimValuesPath"中的第几列数据（从左往右起）
    pointSimValueMin: 0,  //当前业务属性，最小阈值设定
    pointSimValueMax: 100  //当前业务属性，最大阈值设定
  },
  wireframeParams: {
    bShowWireframe: true,  //是否在现实有限元模型的同时显示网格线
    wireframeColor: {  //网格线的颜色设定
      r: 0,
      g: 0,
      b: 0,
      a: 0
    }
  },
  Values: [0.02,0.04,0.06,0.08,0.1,0.12,0.14,0.16,0.18,0.2,0.22,0.24,0.26,0.28,0.3,0.32,0.34,0.36,0.38,0.4,0.42],//颜色的阈值
  Colors:  ["0000FF", "0030FF", "0061FF", "0091FF", "00C2FF", "00F2FF", "00FFDB", "00FFAB", "00FF7A", "00FF4A", "00FF19", "19FF00", "4AFF00", "7AFF00", "ABFF00", "DBFF00", "FFF200", "FFC200", "FF9100", "FF6100", "FF3000", "FF0000"]//颜色的色值，颜色值Colors应该比阈值多一个
});
console.log(res);
```

##### **参数描述：**

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **参数** | | **类型** | **必填** | **取值范围** | **备注** |
| uniqueModelName | | string | 是 |  | 有限元仿真模型的ID，可自定义，供后续消费接口使用 |
| pointsPath | | string | 是 |  | 有限元点数据（dat格式）的本地路径或者内网在线数据  本地路径格式参考：D:/DamTest/ELENOD\_Point.dat；  内网在线数据连接的格式参考：file://10.66.12.53/x.public/exchange/TMP\_THJ/WeiYi/ELENOD\_Point.dat |
| unitPath | | string | 是 |  | 有限元单元体数据（dat格式）的本地路径或者内网在线数据，格式参考点数据 |
| vertexSimValuesPath | | string | 是 |  | 有限元仿真模型的业务属性数据（dat格式）的本地路径或者内网在线数据，格式参考点数据 |
| Coord\_Type | | string | 是 |  | 中心点坐标类型，"Local"是局部坐标，"Geo"是经纬度 |
| Coord | | string | 否 |  | 当上述字段填写"Geo"，本字段生效，并且填写的是有限元中心点在场景中的三轴坐标；  如果上述字段填的是"Local"，本字段可为空 |
| caeModelSimParams | pointSimValueColumnIndex | int | 是 |  | 要呈现当前有限元数据"vertexSimValuesPath"中的第几列数据（从左往右起） |
| pointSimValueMin | float | 是 |  | 当前业务属性对应的最小阈值设定 |
| pointSimValueMax | float | 是 |  | 当前业务属性对应的最大阈值设定 |
| wireframeParams | bShowWireframe | boolean | 是 |  | 是否在现实有限元模型的同时显示网格线，"true"为显示网格，"false"为隐藏网格 |
| wireframeColor | array | 是 |  | 网格线的RGB颜色设定数组 |
| Values | | array | 是 |  | 面向不同业务，可自定义设定各种颜色之间的阈值 |
| Colors | | array | 是 |  | 自定义色卡，每个颜色的HEX色值 |

### 有限元仿真模型数据更新（id: 1517）

#### 有限元仿真模型数据更新

```javascript
const res = await App.WIM.DamCae.SwitchSimData({
  uniqueModelName: "",
  vertexSimValuesPath: "",  //有限元仿真模型的业务属性数据
  caeModelSimParams: {
    pointSimValueColumnIndex: 0,
    pointSimValueMin: 0, 
    pointSimValueMax: 100
  },
  wireframeParams: {
    bShowWireframe: true, 
    wireframeColor: {
      r: 0,
      g: 0,
      b: 0,
      a: 0
    }
  },
  Values: [0.02,0.04,0.06,0.08,0.1,0.12,0.14,0.16,0.18,0.2,0.22,0.24,0.26,0.28,0.3,0.32,0.34,0.36,0.38,0.4,0.42],//颜色的阈值，颜色值Colors应该比阈值多一个
  Colors:  ["0000FF", "0030FF", "0061FF", "0091FF", "00C2FF", "00F2FF", "00FFDB", "00FFAB", "00FF7A", "00FF4A", "00FF19", "19FF00", "4AFF00", "7AFF00", "ABFF00", "DBFF00", "FFF200", "FFC200", "FF9100", "FF6100", "FF3000", "FF0000"]//颜色的色值
});
console.log(res);
```

##### **参数描述：**

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **参数** | | **类型** | **必填** | **取值范围** | **备注** |
| uniqueModelName | | string | 是 |  | 初始化中自定义的有限元模型的ID |
| vertexSimValuesPath | | string | 是 |  | 有限元仿真模型的业务属性数据（dat格式）的本地路径或者内网在线数据，格式参考点数据 |
| caeModelSimParams | pointSimValueColumnIndex | int | 是 |  | 要呈现当前有限元数据"vertexSimValuesPath"中的第几列数据（从左往右起） |
| pointSimValueMin | float | 是 |  | 当前业务属性对应的最小阈值设定 |
| pointSimValueMax | float | 是 |  | 当前业务属性对应的最大阈值设定 |
| wireframeParams | bShowWireframe | boolean | 是 |  | 是否在现实有限元模型的同时显示网格线，"true"为显示网格，"false"为隐藏网格 |
| wireframeColor | array | 是 |  | 网格线的RGB颜色设定数组 |
| Values | | array | 是 |  | 面向不同业务，可自定义设定各种颜色之间的阈值 |
| Colors | | array | 是 |  | 自定义色卡，每个颜色的HEX色值 |

### 有限元仿真模型渲染效果显隐控制（id: 1518）

#### 有限元仿真模型渲染效果显隐控制

```javascript
const res = await App.WIM.DamCae.ShowOrHideDamCaeModel({
  uniqueModelName: "",  //初始化中自定义的有限元模型的ID
  bShow: true  //有限元模型显隐控制
});
console.log(res);
```

##### **参数描述：**

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **参数** | | **类型** | **必填** | **取值范围** | **备注** |
| uniqueModelName | | string | 是 |  | 初始化中自定义的有限元模型的ID |
| bShow | | boolean | 是 |  | 有限元模型显隐控制，"true"为隐藏，"false"为显示 |

### 有限元仿真模型位置的偏移和旋转控制（id: 1519）

#### 有限元仿真模型位置的偏移和旋转控制

```javascript
const res = await App.WIM.DamCae.SetDamCaeModelOffset({
  uniqueModelName: "",  
  positionOffset: [0, 0, 0], 
  rotatorOffset: {  
    pitch: 0,
    yaw: 0,
    roll: 0
  }
});
console.log(res);
```

##### **参数描述：**

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **参数** | | **类型** | **必填** | **取值范围** | **备注** |
| uniqueModelName | | string | 是 |  | 初始化中自定义的有限元模型的ID |
| positionOffset | | string | 是 |  | 有限元模型三轴位置的相对偏移设定 |
| rotatorOffset | | boolean | 是 |  | 有限元模型的旋转控制 |

### 有限元仿真模型的剖切（id: 1520）

#### 有限元仿真模型的剖切

```javascript
const res = await App.WIM.DamCae.RunCut({
  uniqueModelName: "",  //初始化中自定义的有限元模型的ID
  cutPosition: 0,  //相对有限元中心的剖切距离，单位：米；
  cutDirection: "",  //剖切的方向，"X_AXIS"为X轴剖切，"Y_AXIS"为y轴剖切
  bCutLessThan: true,  //剖切方式设定
  bHideCutFrame: true,  //是否在剖切的同时，把被剖切部分的网格也一并隐藏
  bEnableCut: true //剖切状态重置
});
console.log(res);
```

##### **参数描述：**

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **参数** | | **类型** | **必填** | **取值范围** | **备注** |
| uniqueModelName | | string | 是 |  | 初始化中自定义的有限元模型的ID |
| cutPosition | | string | 是 |  | 相对有限元中心的剖切距离，单位：米； |
| cutDirection | | string | 是 | "X\_AXIS"  或  "Y\_AXIS" | 剖切的方向  "X\_AXIS"为X轴剖切  "Y\_AXIS"为y轴剖切  当上一次剖切是x轴的状态下，再剖切y轴时，会先恢复状态再切y轴设定的数值，不会基于x轴剖切基础上再对y轴剖切 |
| bCutLessThan | | boolean | 是 |  | 剖切方式设定，"true"为切除小于给定数值的部分，"false"为切除大于给定数值的部分 |
| bHideCutFrame | | boolean | 是 |  | 网格是否受剖切的影响，"true"为剖切的同时，被剖切部分的网格一起会被隐藏掉，"false"为剖切的时候，不会影响网格的显示 |
| bEnableCut | | boolean | 是 |  | 剖切状态重置，"false"为关闭剖切状态，恢复整体，"true"为剖切状态 |

### 有限元仿真模型渲数据删除（id: 1521）

#### 有限元仿真模型渲数据删除

```javascript
const res = await App.WIM.DamCae.UnloadDamCaeData({
  uniqueModelName: ""  //初始化中自定义的有限元模型的ID
});
console.log(res);
```

##### **参数描述：**

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **参数** | | **类型** | **必填** | **取值范围** | **备注** |
| uniqueModelName | | string | 是 |  | 初始化中自定义的有限元模型的ID |

## 点云数据渲染

### 加载数据创建点云模型并渲染（id: 1522）

#### 加载数据创建点云模型并渲染

```javascript
const res = await App.WIM.PointCloudSim.Create({
  PointSimName: "TEST",  //点云模型ID
  LocalDataUrl: "",  //点云的点位数据（json格式）的本地路径或内网在线IP地址
  PollutionDataUrl: [""],  //点云模型的业务属性数据（json格式）的本地路径或内网在线IP地址
  LocalDataUrl: false;  //是否开启插值计算
  Coordinate: "Coordinate",  //点云位置数据坐标格式
  CurrentValueIndex: 0,  //初始播放的数据时序
  PointSize: 2.5,  //点云的尺寸
  Offset: [0, 0, 0],  //点云的位置偏移值，单位：米
  Values: [0.29, 0.31, 0.33, 0.35],  //点云模型对应色卡阈值的设定
  Colors: ["#00ff00", "#55ff00",  "#ffff00", "#ff5500","#ff0000"],  //点云颜色的HEX色值
  Opacity: 0.05  //点云透明度
});
console.log(res);
```

##### **参数描述：**

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **参数** | | **类型** | **必填** | **取值范围** | **备注** |
| PointSimName | | string | 是 |  | 点云模型ID，可自定义，供后续消费接口使用 |
| LocalDataUrl | | string | 是 |  | 点云点位数据的本地路径或内网在线数据链接，目前暂时只支持json格式；  本地路径格式参考：D:/TestCode/PointCloudData.json；  内网在线数据链接的格式参考：file://10.66.12.53/x.public/exchange/TMP\_THJ/PointCloud/pollution0.json |
| PollutionDataUrl | | string | 是 |  | 点云模型业务数据的本地路径或内网在线数据链接，格式同"LocalDataUrl"，目前暂时只支持json格式；  本字段，可以填一个路径，或多个路径数组；  一个路径的场合，只读这一份数据，多个路径数组的场合，则是可以通过时序播放来播放多个时序的变化； |
| Interpolation | | boolean | 是 | "true"或"false" | 是否开启插值计算，"true"为开启，"false"为不开启；  当点数据量密且多的时候，建议开启此项，点数量稀少的时候不建议开启； |
| Coordinate | | string | 是 | "Local"或"Coordinate" | 点云位置数据坐标格式，"Local"是局部坐标，"Coordinate"是经纬度坐标； |
| CurrentValueIndex | | int | 是 |  | 初始播放的数据时序，"PollutionDataUrl"数组中的索引编号，从0开始 |
| PointSize | | float | 是 |  | 点云的尺寸 |
| Offset | | array | 是 |  | 点云的位置偏移值，坐标为米 |
| Values | | array | 是 |  | 对应"Colors"颜色的数值阈值，应该比"Colors"多一个 |
| Colors | | array | 是 |  | HEX色值，可根据不同数值阈值对应设定色值 |
| Opacity | | float | 是 |  | 点云透明度 |

### 切换时序数据（id: 1534）

#### 切换时序数据

```javascript
const res = await App.WIM.PointCloudSim.SetCurrentValueIndex({
  PointSimName: "TEST",  //点云初始化创建的模型ID
  CurrentValueIndex: 0,  //需要查看的指定索引编号
  Time: 1  //过渡到指定时序的时间，单位：秒
});
console.log(res);
```

##### **参数描述：**

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **参数** | | **类型** | **必填** | **取值范围** | **备注** |
| PointSimName | | string | 是 |  | 点云模型ID |
| CurrentValueIndex | | int | 是 |  | 目标时序的编号，在创建点云时加载的数据就只有一个的时候，这里只能填0；  当加载了多组时序数据时，可设定此项，编号从0开始； |
| Time | | array | 是 |  | 过渡到指定时序的时间，单位：秒 |

### 更新点云参数演示和设定（id: 1535）

#### 更新点云参数演示和设定

```javascript
const res = await App.WIM.PointCloudSim.Update({
  PointSimName: "TEST",  //点云初始化创建的模型ID
  PointSize: 3,  //点云的尺寸
  Offset: [0, 0, 0],  //点云的位置偏移值，单位：米
  Values: [0.29, 0.31, 0.33, 0.35],  //点云模型对应色卡阈值的设定
  Colors: ["#00ff00", "#55ff00",  "#ffff00", "#ff5500","#ff0000"],  //点云颜色的HEX色值
  Opacity: 0.05  //点云透明度
});
console.log(res);
```

##### **参数描述：**

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **参数** | | **类型** | **必填** | **取值范围** | **备注** |
| PointSimName | | string | 是 |  | 点云模型ID |
| PointSize | | float | 是 |  | 点云的尺寸 |
| Offset | | array | 是 |  | 点云的位置偏移值，坐标为米 |
| Values | | array | 是 |  | 对应"Colors"颜色的数值阈值，应该比"Colors"多一个 |
| Colors | | array | 是 |  | HEX色值，可根据不同数值阈值对应设定色值 |
| Opacity | | float | 是 |  | 点云透明度 |

### 点云效果位置偏移控制（id: 1536）

#### 点云效果位置偏移控制

```javascript
const res = await App.WIM.PointCloudSim.SetOffset({
  PointSimName: "TEST",  //点云初始化创建的模型ID
  Offset: [0, 0, 0],  //点云的位置偏移值，单位：米
  Time: 1  //偏移所用时间，单位：秒
});
console.log(res);
```

##### **参数描述：**

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **参数** | | **类型** | **必填** | **取值范围** | **备注** |
| PointSimName | | string | 是 |  | 点云模型ID |
| Offset | | array | 是 |  | 点云模型位置的三轴偏移量，单位：米； |
| Time | | int | 是 |  | 偏移到指定位置所用时间，单位：秒； |

### 点云数据的显隐（id: 1537）

#### 点云数据的显隐

```javascript
const res = await App.WIM.PointCloudSim.SetHidden({
  PointSimName: "TEST",  //点云初始化创建的模型ID
  bHidden: true  //显隐设置
});
console.log(res);
```

##### **参数描述：**

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **参数** | | **类型** | **必填** | **取值范围** | **备注** |
| PointSimName | | string | 是 |  | 点云模型ID |
| bHidden | | boolean | 是 | "true"或"false" | 显隐设置，"true"为隐藏，"false"为显示 |

### 删除点云数据（id: 1538）

#### 删除点云数据

```javascript
const res = await App.WIM.PointCloudSim.Remove({
  PointSimName: "TEST"  //点云初始化创建的模型ID
});
console.log(res);
```

##### **参数描述：**

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **参数** | | **类型** | **必填** | **取值范围** | **备注** |
| PointSimName | | string | 是 |  | 点云模型ID |

## 动态水体功能

### 动态水体生成（id: 1539）

#### 本地路径加载动态水体数据

```javascript
const res = await App.WIM.WimDynamicWater.GenerateRiverSurface({
    "path": "E:/河道数据", // 河道源数据的本地目录路径，需要把所有矢量和栅格数据放在同一个目录下。
    "offset": [0, 0, -4] //生成时对河道模型的偏移值，可以快速和场景底板进行对位，单位为米。
  })
console.log(res);
if (res.success) {
    const dynamicWater = res.result.object;
    console.log(dynamicWater.eid)    
    cache.set('dynamicWater', dynamicWater)
};
```

##### **参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| path | string | 是 |  | 本地存放河道矢量数据、DEM高程信息数据的本地目录 |
| offset | array | 是 |  | 生成后水体相对于DEM的三轴偏移量 |

#### 在线链接加载动态水体数据

```javascript
const res = await App.WIM.WimDynamicWater.GenerateRiverSurfaceFromRemote({
    "TifUrl": "https://wimgis20251121.tos-cn-shanghai.volces.com/dynamic_water/dynamic_water.tif",
    "DbfUrl": "https://wimgis20251121.tos-cn-shanghai.volces.com/dynamic_water/dynamic_water.dbf",
    "PrjUrl": "https://wimgis20251121.tos-cn-shanghai.volces.com/dynamic_water/dynamic_water.prj",
    "ShpUrl": "https://wimgis20251121.tos-cn-shanghai.volces.com/dynamic_water/dynamic_water.shp",
    "ShxUrl": "https://wimgis20251121.tos-cn-shanghai.volces.com/dynamic_water/dynamic_water.shx",
    "offset": [0, 0, -4]
  })
console.log(res);
if (res.success) {
    const dynamicWater = res.result.object;
    console.log(dynamicWater.eid)    
    cache.set('dynamicWater', dynamicWater)
};
```

##### **参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| TifUrl | string | 是 |  | DEM高程信息的在线链接地址 |
| DbfUrl | string | 是 |  | 河道矢量dbf数据在线链接地址 |
| PrjUrl | string | 是 |  | 河道矢量prj数据在线链接地址 |
| ShpUrl | string | 是 |  | 河道矢量shp数据在线链接地址 |
| ShxUrl | string | 是 |  | 河道矢量shx数据在线链接地址 |
| offset | array | 是 |  | 生成后水体相对于DEM的三轴偏移量 |

### 动态水体编辑（id: 1540）

#### 扩展水体

```javascript
const dynamicWaterEntity = cache.get('dynamicWater')
const res = await dynamicWaterEntity.ExpandRiverSurface({
    width: 2
})
console.log(res);
```

##### **参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| width | float | 是 |  | 设置后可对水体两边或轮廓向外拓宽宽度，单位：米 |

#### 整体抬高河面

```javascript
const dynamicWaterEntity = cache.get('dynamicWater')
const res = await dynamicWaterEntity.RaiseRiverSurface({
    changeHeight: 2,//在原河面高程的基础上整体变化的高度，正值抬升，负值下降。单位为米
    duration: 2 //河道整体抬升变化的持续时间，单位为秒。
})
console.log(res);
```

##### **参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| changeHeight | float | 是 |  | 相对于“DEM”的相对高度，进行水体升降，正值抬升，负值下降，单位：米 |
| duration | float | 是 |  | 水体整体抬升变化的持续时间，单位：秒 |

#### 更新水体材质

```javascript
const dynamicWaterEntity = cache.get('dynamicWater')
const res = await dynamicWaterEntity.UpdateRiverMaterial({
    reverseDirection: false, //水流方向反向
    speed: 0.1,//水流速度，取值>0
    rippleScale: 2 //波纹缩放，取值>0
})
console.log(res);
```

##### **参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| reverseDirection | boolean | 是 | true或false | 水流方向是否反向 |
| speed | float | 是 |  | 水流速度，取值>0 |
| rippleScale | float | 是 |  | 波纹缩放，取值>0 |

#### 从本地加载河道断面数据

```javascript
const dynamicWaterEntity = cache.get('dynamicWater')
const res = await dynamicWaterEntity.LoadRiverSectionData({
    path:  "E:/断面信息.csv",
})
console.log(res);
```

##### **参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| path | string | 是 |  | csv格式的断面本地路径 |

#### 从网络URL地址加载河道断面数据

```javascript
const dynamicWaterEntity = cache.get('dynamicWater')
const res = await dynamicWaterEntity.LoadRiverSectionDataFromRemote({
    url:  "http://10.100.10.102:9000/test/river.csv",
})
console.log(res);
```

##### **参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| url | string | 是 |  | csv格式的断面在线链接 |

#### 河道水位断面驱动变化

```javascript
const dynamicWaterEntity = cache.get('dynamicWater')
const res = await dynamicWaterEntity.RaiseRiverSection({
    sections:    [
    {
      "index": "0",
      "destHeight": "10",
      "duration": "10",
      },
    {
      "index": "1",
      "destHeight": "10",
      "duration": "10",
      }
    ],
})
console.log(res);
```

##### **参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| index | string | 是 |  | 设置水体高度变化的断面ID编号 |
| destHeight | string | 是 |  | 相对于“DEM”的相对高度，进行各断面的水体升降，正值抬升，负值下降，单位：米 |
| duration | string | 是 |  | 断面水体高度变化的持续时间，单位：秒 |

#### 按河道分段配置洪峰演进

```javascript
const dynamicWaterEntity = cache.get('dynamicWater')
const res = await dynamicWaterEntity.ConfigFloodPeakSegments({
    segments:    [
    {
      "segmentIndex": "0",
      "headHeight": "65",
      "normalHeight": "50",
      "duration": "5"
      },
    {
      "segmentIndex": "1",
      "headHeight": "65",
      "normalHeight": "50",
      "duration": "6"
      }
  ],
})
console.log(res);
```

##### **参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| segmentIndex | string | 是 |  | 设置演进时各断面ID编号 |
| headHeight | string | 是 |  | 波头到达对应断面时的高度，单位：米 |
| normalHeight | string | 是 |  | 非波头经过时各断面的常态水位高度，单位：米 |
| duration | float | 是 |  | 波头推进速度，单位：公里（千米）/小时，不填则是默认速度 |

#### 控制河道洪峰演进的播放/暂停

```javascript
const dynamicWaterEntity = cache.get('dynamicWater')
const res = await dynamicWaterEntity.PlayFloodPeak({
    mode:1,
})
console.log(res);
```

##### **参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| mode | int | 是 | 0或1 | 0为播放，1为暂停 |

#### 跳转到指定的时间处播放洪峰演进

```javascript
const dynamicWaterEntity = cache.get('dynamicWater')
const res = await dynamicWaterEntity.JumpToFloodPeakTime({
    time:1,
})
console.log(res);
```

##### **参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| time | int | 是 |  | 设置跳转到指定的时间，单位：秒 |

#### 跳转到指定河道分段的起始处播放洪峰演进

```javascript
const dynamicWaterEntity = cache.get('dynamicWater')
const res = await dynamicWaterEntity.JumpToFloodPeakSegment({
    segmentIndex:1,
})
console.log(res);
```

##### **参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| segmentIndex | int | 是 |  | 设置跳转到指定的断面编号 |

#### 设置洪峰演进播放倍速

```javascript
const dynamicWaterEntity = cache.get('dynamicWater')
const res = await dynamicWaterEntity.SetFloodPeakSpeedMultiplier({
    multiplier:3,
})
console.log(res);
```

##### **参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| multiplier | float | 是 |  | 设置演进倍速 |

### 获取坐标点当前的水位高度（id: 1541）

#### 获取坐标点当前的水位高度

```javascript
const dynamicWaterEntity = cache.get('dynamicWater')
const res = await dynamicWaterEntity.GetRiverHeight({
      "coordinate": [
    {
      "lon": 110.365248,
      "lat": 20.0199588
    },
    {
      "lon": 110.365248,
      "lat": 20.0199588
    }
    ]
})
console.log(res);
```

##### **参数描述：**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **参数** | **类型** | **必填** | **取值范围** | **备注** |
| lon | float | 是 |  | 需要查询点位的经度坐标 |
| lat | float | 是 |  | 需要查询点位的纬度坐标 |
