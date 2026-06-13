# LCCC Clone API 接口说明

> 老挝重庆商会网站 - API 文档
> 基础地址：`http://localhost:5002`

---

## 目录

- [公开接口](#-公开接口无需登录)
- [认证接口](#-认证接口)
- [管理接口](#-管理接口需登录)

---

## 📡 公开接口（无需登录）

### 1. 获取文章列表

```
GET /api/articles
```

**参数：**

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `page` | int | 否 | 页码，默认 1 |
| `per_page` | int | 否 | 每页数量，默认 20 |
| `category_id` | int | 否 | 分类 ID |
| `is_published` | int | 否 | 发布状态：1=已发布, 0=草稿 |

**示例：**

```bash
curl "http://localhost:5002/api/articles?page=1&per_page=10&category_id=1"
```

**返回：**

```json
{
  "code": 0,
  "msg": "ok",
  "data": [
    {
      "id": 7,
      "title": "中广核老挝北部清洁能源基地项目详情",
      "summary": "",
      "content": "...",
      "cover_image": "/upload/xxx.jpg",
      "category_id": 1,
      "is_published": 1,
      "is_home_featured": 0,
      "created_at": "2026-06-13 14:28:26",
      "views": 0
    }
  ]
}
```

---

### 2. 获取文章详情

```
GET /api/articles/<id>
```

**示例：**

```bash
curl "http://localhost:5002/api/articles/7"
```

**返回：**

```json
{
  "code": 0,
  "msg": "ok",
  "data": {
    "id": 7,
    "title": "中广核老挝北部清洁能源基地项目详情",
    "category_id": 1,
    ...
  }
}
```

---

### 3. 获取分类列表

```
GET /api/categories
```

**返回：**

```json
{
  "code": 0,
  "data": [
    { "id": 1, "name": "商会动态", "name_lo": "", "icon": "", "sort_order": 1 },
    { "id": 2, "name": "经贸信息", "name_lo": "", "icon": "", "sort_order": 2 }
  ]
}
```

---

### 4. 获取理事单位列表

```
GET /api/members
```

**返回：**

```json
{
  "code": 0,
  "data": [
    {
      "id": 1,
      "name": "薛宝华",
      "title": "",
      "company": "中国太平保险印尼有限公司",
      "avatar": "",
      "sort_order": 1,
      "is_published": 1
    }
  ]
}
```

---

### 5. 获取轮播图列表

```
GET /api/banners
```

**返回：**

```json
{
  "code": 0,
  "data": [
    {
      "id": 1,
      "title": "轮播标题",
      "subtitle": "副标题",
      "image_url": "/upload/xxx.jpg",
      "link_url": "",
      "sort_order": 1,
      "is_published": 1
    }
  ]
}
```

---

### 6. 获取网站设置

```
GET /api/settings
```

**返回：**

```json
{
  "code": 0,
  "data": {
    "site_name": "老挝重庆商会",
    "about_banner": "/upload/xxx.jpg",
    "about_intro": "商会简介...",
    "cat1_banner": "/upload/xxx.jpg",
    "cat2_banner": "/upload/xxx.jpg",
    ...
  }
}
```

---

### 7. 提交留言

```
POST /api/contact
Content-Type: application/json
```

**Body：**

```json
{
  "name": "张三",
  "email": "zhangsan@example.com",
  "phone": "+856209999999",
  "message": "我想咨询加入商会..."
}
```

**返回：**

```json
{ "code": 0, "msg": "留言提交成功！我们会尽快与您联系。" }
```

---

## 🔐 认证接口

### 1. 登录

```
POST /api/auth/login
Content-Type: application/json
```

**Body：**

```json
{
  "username": "admin",
  "password": "admin123"
}
```

**返回：**

```json
{
  "code": 0,
  "msg": "登录成功",
  "data": { "username": "admin" }
}
```

> 登录后 session 自动保存，后续请求自动携带登录状态。

---

### 2. 退出登录

```
POST /api/auth/logout
```

**返回：**

```json
{ "code": 0, "msg": "已退出" }
```

---

### 3. 检查登录状态

```
GET /api/auth/check
```

**返回（已登录）：**

```json
{ "code": 0, "msg": "已登录", "data": { "username": "admin" } }
```

**返回（未登录）：**

```json
{ "code": 401, "msg": "未登录", "data": null }
```

---

### 4. 修改密码

```
POST /api/auth/change_password
Content-Type: application/json
```

**Body：**

```json
{
  "old_password": "旧密码",
  "new_password": "新密码"
}
```

---

## 🔒 管理接口（需登录）

> 以下接口需先调用 `/api/auth/login` 获取 session。

### 1. 创建文章

```
POST /api/articles
Content-Type: application/json
```

**Body：**

```json
{
  "title": "文章标题",
  "title_lo": "老挝语标题（可选）",
  "summary": "摘要",
  "content": "正文（支持HTML）",
  "cover_image": "/upload/xxx.jpg",
  "category_id": 1,
  "is_published": 1,
  "is_home_featured": 0
}
```

---

### 2. 更新文章

```
PUT /api/articles/<id>
Content-Type: application/json
```

**Body：** 同创建文章。

---

### 3. 删除文章

```
DELETE /api/articles/<id>
```

---

### 4. 创建分类

```
POST /api/categories
Content-Type: application/json
```

```json
{
  "name": "分类名称",
  "name_lo": "老挝语名称",
  "icon": "图标",
  "sort_order": 1
}
```

---

### 5. 更新/删除分类

```
PUT /api/categories/<id>
DELETE /api/categories/<id>
```

---

### 6. 理事单位管理

```
POST   /api/members          # 创建
PUT    /api/members/<id>     # 更新
DELETE /api/members/<id>     # 删除
```

**创建/更新 Body：**

```json
{
  "name": "姓名",
  "title": "职位/头衔",
  "company": "公司/单位",
  "avatar": "/upload/xxx.jpg",
  "sort_order": 1,
  "is_published": 1
}
```

---

### 7. 轮播图管理

```
POST   /api/banners          # 创建
PUT    /api/banners/<id>     # 更新
DELETE /api/banners/<id>     # 删除
```

**Body：**

```json
{
  "title": "标题",
  "subtitle": "副标题",
  "image_url": "/upload/xxx.jpg",
  "link_url": "",
  "sort_order": 1,
  "is_published": 1
}
```

---

### 8. 留言管理

```
GET    /api/messages                # 获取留言列表
POST   /api/messages/<id>/read      # 标记已读
DELETE /api/messages/<id>           # 删除留言
GET    /api/messages/unread_count   # 未读数量
```

---

### 9. 更新网站设置

```
PUT /api/settings
Content-Type: application/json
```

**Body（可只传需要修改的字段）：**

```json
{
  "site_name": "老挝重庆商会",
  "about_banner": "/upload/xxx.jpg",
  "about_title": "关于我们",
  "article_banner": "/upload/xxx.jpg",
  "cat2_banner": "/static/image/newsBg.jpg",
  "about_carousel_1": "/upload/xxx.jpg",
  ...
}
```

> 所有页面设置字段均可通过此接口修改，字段名见后台「页面内容设置」页面的 input id。

---

### 10. 仪表盘统计

```
GET /api/dashboard/stats
```

**返回：**

```json
{
  "code": 0,
  "data": {
    "article_count": 12,
    "published_count": 12,
    "member_count": 10,
    "message_count": 0,
    "unread_count": 0
  }
}
```

---

### 11. 图片上传

```
POST /api/upload
Content-Type: multipart/form-data
```

**参数：** `file` — 图片文件

**支持格式：** png, jpg, jpeg, gif, webp, svg, bmp

**示例：**

```bash
curl -X POST http://localhost:5002/api/upload \
  -F "file=@图片.jpg"
```

**返回：**

```json
{
  "code": 0,
  "msg": "上传成功",
  "data": { "url": "/upload/1781331778_4730f966.jpg", "filename": "1781331778_4730f966.jpg" }
}
```

> 上传后的图片通过 `http://localhost:5002/upload/文件名` 访问。

---

## ⚠️ 通用返回格式

所有 API 返回统一格式：

```json
{
  "code": 0,         // 0=成功, 非0=失败
  "msg": "ok",       // 状态消息
  "data": { ... }    // 数据（具体内容因接口而异）
}
```

---

*最后更新：2026-06-13*
