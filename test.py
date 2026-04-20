import flet as ft


# -----------------------------
# Design goals derived from the project overview:
# 1. Desktop-first layout
# 2. Clear navigation for five core functions
# 3. Central workspace for high-frequency tasks
# 4. Lightweight, modern, readable visual hierarchy
# 5. Flet-compatible component structure for future expansion
# -----------------------------


PRIMARY = ft.Colors.GREEN_600
BG = ft.Colors.GREY_50
CARD = ft.Colors.WHITE
TEXT = ft.Colors.BLUE_GREY_900
MUTED = ft.Colors.BLUE_GREY_400
BORDER = ft.Colors.BLUE_GREY_100
ACCENT = ft.Colors.AMBER_600


class NavItem(ft.Container):
    def __init__(self, icon, label, selected=False, on_click=None):
        super().__init__()
        self.expand = False
        self.border_radius = 14
        self.padding = ft.padding.symmetric(horizontal=14, vertical=12)
        self.ink = True
        self.on_click = on_click
        self.bgcolor = ft.Colors.with_opacity(0.12, PRIMARY) if selected else None
        self.content = ft.Row(
            controls=[
                ft.Icon(icon, size=20, color=PRIMARY if selected else TEXT),
                ft.Text(
                    label,
                    size=14,
                    weight=ft.FontWeight.W_600 if selected else ft.FontWeight.W_500,
                    color=TEXT,
                ),
            ],
            spacing=12,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        )


class SectionCard(ft.Container):
    def __init__(self, title, subtitle=None, content=None, height=None, expand=False):
        super().__init__()
        self.expand = expand
        self.height = height
        self.bgcolor = CARD
        self.border = ft.border.all(1, BORDER)
        self.border_radius = 20
        self.padding = 20
        self.content = ft.Column(
            controls=[
                ft.Text(title, size=18, weight=ft.FontWeight.BOLD, color=TEXT),
                ft.Text(subtitle, size=12, color=MUTED) if subtitle else ft.Container(),
                ft.Container(height=8 if subtitle else 2),
                content if content else ft.Container(),
            ],
            spacing=0,
            expand=True,
        )


def stat_chip(icon, label, value, color=PRIMARY):
    return ft.Container(
        bgcolor=ft.Colors.WHITE,
        border=ft.border.all(1, BORDER),
        border_radius=16,
        padding=16,
        content=ft.Row(
            controls=[
                ft.Container(
                    width=42,
                    height=42,
                    border_radius=12,
                    bgcolor=ft.Colors.with_opacity(0.12, color),
                    alignment=ft.alignment.center,
                    content=ft.Icon(icon, color=color, size=20),
                ),
                ft.Column(
                    controls=[
                        ft.Text(label, size=12, color=MUTED),
                        ft.Text(value, size=18, weight=ft.FontWeight.BOLD, color=TEXT),
                    ],
                    spacing=4,
                ),
            ],
            spacing=12,
        ),
    )


def recipe_pipeline_view():
    steps = [
        ("Agent 1", "基础信息输入", "用户画像、标签化、偏好采集"),
        ("Agent 2", "营养计算", "热量与宏/微量营养分配"),
        ("Agent 3", "食谱生成", "按目标生成具体餐次内容"),
        ("Agent 4", "质量检验", "规则校验、营养平衡、可执行性"),
        ("Output", "食谱输出", "支持修改建议、归档与标签"),
    ]

    controls = []
    for i, (tag, title, desc) in enumerate(steps):
        controls.append(
            ft.Container(
                border=ft.border.all(1, BORDER),
                border_radius=18,
                padding=16,
                bgcolor=ft.Colors.with_opacity(0.04, PRIMARY) if i < 4 else ft.Colors.with_opacity(0.08, ACCENT),
                content=ft.Column(
                    controls=[
                        ft.Text(tag, size=11, color=MUTED, weight=ft.FontWeight.W_600),
                        ft.Text(title, size=16, weight=ft.FontWeight.BOLD, color=TEXT),
                        ft.Text(desc, size=12, color=ft.Colors.BLUE_GREY_600),
                    ],
                    spacing=6,
                ),
            )
        )
        if i < len(steps) - 1:
            controls.append(ft.Icon(ft.Icons.ARROW_DOWNWARD_ROUNDED, color=MUTED, size=18))

    return ft.Column(controls=controls, spacing=10, scroll=ft.ScrollMode.AUTO)


def database_panel():
    return ft.Column(
        controls=[
            ft.ListTile(
                leading=ft.Icon(ft.Icons.DATASET_OUTLINED, color=PRIMARY),
                title=ft.Text("营养数据库"),
                subtitle=ft.Text("当前可接入 FatSecret，本地 JSON / SQLite 缓存加速检索"),
            ),
            ft.Divider(height=1, color=BORDER),
            ft.ListTile(
                leading=ft.Icon(ft.Icons.SAVE_OUTLINED, color=ACCENT),
                title=ft.Text("食谱归档"),
                subtitle=ft.Text("支持打标签：减脂 / 增肌 / 家常 / 快手 / 宿舍 / 外食"),
            ),
            ft.Divider(height=1, color=BORDER),
            ft.ListTile(
                leading=ft.Icon(ft.Icons.HISTORY_OUTLINED, color=ft.Colors.BLUE_600),
                title=ft.Text("基于反馈迭代"),
                subtitle=ft.Text("根据用户进食体验更新推荐逻辑"),
            ),
        ],
        spacing=6,
    )


def content_recommend_panel():
    return ft.Column(
        controls=[
            ft.ResponsiveRow(
                controls=[
                    ft.Container(
                        col={"sm": 12, "md": 4},
                        padding=12,
                        border=ft.border.all(1, BORDER),
                        border_radius=16,
                        content=ft.Column(
                            controls=[
                                ft.Icon(ft.Icons.PLAY_CIRCLE_OUTLINE_ROUNDED, color=PRIMARY),
                                ft.Text("菜谱教学", weight=ft.FontWeight.BOLD),
                                ft.Text("视频推荐、步骤讲解、适合家庭烹饪用户", size=12, color=MUTED),
                            ],
                            spacing=8,
                        ),
                    ),
                    ft.Container(
                        col={"sm": 12, "md": 4},
                        padding=12,
                        border=ft.border.all(1, BORDER),
                        border_radius=16,
                        content=ft.Column(
                            controls=[
                                ft.Icon(ft.Icons.STORE_MALL_DIRECTORY_OUTLINED, color=ft.Colors.RED_400),
                                ft.Text("餐馆推荐", weight=ft.FontWeight.BOLD),
                                ft.Text("发现优质餐馆，后续可叠加评分与场景推荐", size=12, color=MUTED),
                            ],
                            spacing=8,
                        ),
                    ),
                    ft.Container(
                        col={"sm": 12, "md": 4},
                        padding=12,
                        border=ft.border.all(1, BORDER),
                        border_radius=16,
                        content=ft.Column(
                            controls=[
                                ft.Icon(ft.Icons.SHOPPING_BAG_OUTLINED, color=ft.Colors.ORANGE_500),
                                ft.Text("速食购买指南", weight=ft.FontWeight.BOLD),
                                ft.Text("用于整合比价、配料分析、购买建议", size=12, color=MUTED),
                            ],
                            spacing=8,
                        ),
                    ),
                ]
            )
        ]
    )


def education_feed_panel():
    return ft.Column(
        controls=[
            ft.ListTile(
                leading=ft.Icon(ft.Icons.SHIELD_OUTLINED, color=ft.Colors.RED_400),
                title=ft.Text("食品安全科普"),
                subtitle=ft.Text("风险识别、储存建议、谣言辨析、热点事件解读"),
            ),
            ft.ListTile(
                leading=ft.Icon(ft.Icons.MONITOR_HEART_OUTLINED, color=ft.Colors.GREEN_700),
                title=ft.Text("食品营养科普"),
                subtitle=ft.Text("更易懂的专业化内容，而不是纯知识堆砌"),
            ),
            ft.ListTile(
                leading=ft.Icon(ft.Icons.PUBLIC_ROUNDED, color=ft.Colors.BLUE_500),
                title=ft.Text("实时内容更新"),
                subtitle=ft.Text("预留网络抓取与客户端推送更新入口"),
            ),
        ],
        spacing=4,
    )


def diet_record_panel():
    return ft.Column(
        controls=[
            ft.Row(
                controls=[
                    ft.OutlinedButton(icon=ft.Icons.ADD_ROUNDED, text="添加饮食记录"),
                    ft.OutlinedButton(icon=ft.Icons.ANALYTICS_OUTLINED, text="查看周报"),
                    ft.FilledButton(icon=ft.Icons.STAR_OUTLINE_ROUNDED, text="生成评价"),
                ],
                wrap=True,
            ),
            ft.Container(height=12),
            ft.DataTable(
                column_spacing=24,
                columns=[
                    ft.DataColumn(ft.Text("日期")),
                    ft.DataColumn(ft.Text("餐次")),
                    ft.DataColumn(ft.Text("内容")),
                    ft.DataColumn(ft.Text("热量")),
                    ft.DataColumn(ft.Text("评价")),
                ],
                rows=[
                    ft.DataRow(cells=[
                        ft.DataCell(ft.Text("04-20")),
                        ft.DataCell(ft.Text("早餐")),
                        ft.DataCell(ft.Text("燕麦 + 鸡蛋 + 牛奶")),
                        ft.DataCell(ft.Text("420 kcal")),
                        ft.DataCell(ft.Text("均衡")),
                    ]),
                    ft.DataRow(cells=[
                        ft.DataCell(ft.Text("04-20")),
                        ft.DataCell(ft.Text("午餐")),
                        ft.DataCell(ft.Text("鸡胸肉饭 + 蔬菜")),
                        ft.DataCell(ft.Text("610 kcal")),
                        ft.DataCell(ft.Text("蛋白充足")),
                    ]),
                ],
            ),
        ],
        spacing=0,
    )


def right_side_panel():
    return ft.Column(
        controls=[
            SectionCard(
                "今日目标",
                "围绕“吃得安心、吃得营养、吃得美味”组织信息层级",
                ft.Column(
                    controls=[
                        ft.ProgressBar(value=0.72, color=PRIMARY, bgcolor=ft.Colors.GREEN_50, bar_height=10),
                        ft.Row(
                            controls=[
                                ft.Text("已完成 72%", size=12, color=MUTED),
                                ft.Text("建议补充晚餐蔬菜", size=12, color=TEXT),
                            ],
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        ),
                    ],
                    spacing=10,
                ),
            ),
            ft.Container(height=12),
            SectionCard(
                "设计要点",
                content=ft.Column(
                    controls=[
                        ft.Text("• 左侧导航固定，减少桌面端切换成本", size=12, color=TEXT),
                        ft.Text("• 中央工作台承载主要业务与数据表单", size=12, color=TEXT),
                        ft.Text("• 右侧面板负责建议、状态、快捷操作", size=12, color=TEXT),
                        ft.Text("• 统一圆角卡片与浅色边框，强调简约感", size=12, color=TEXT),
                    ],
                    spacing=8,
                ),
            ),
            ft.Container(height=12),
            SectionCard(
                "技术映射",
                content=ft.Column(
                    controls=[
                        ft.Text("UI：Flet", size=12),
                        ft.Text("多 Agent：CrewAI", size=12),
                        ft.Text("数据层：SQLModel / SQLite / JSON", size=12),
                        ft.Text("网络服务：DrissionPage 或 Crawlee-python", size=12),
                        ft.Text("打包：Flet + Nuitka / Inno Setup", size=12),
                    ],
                    spacing=6,
                ),
            ),
        ],
        spacing=0,
        scroll=ft.ScrollMode.AUTO,
    )


class DashboardApp:
    def __init__(self, page: ft.Page):
        self.page = page
        self.current_tab = "dashboard"
        self.content_host = ft.Container(expand=True)
        self.nav_column = ft.Column(spacing=8)
        self.build_page()
        self.switch_tab("dashboard")

    def build_page(self):
        self.page.title = "营养与饮食助手 - Desktop UI Prototype"
        self.page.bgcolor = BG
        self.page.theme_mode = ft.ThemeMode.LIGHT
        self.page.padding = 0
        self.page.window.min_width = 1280
        self.page.window.min_height = 820

        self.page.appbar = ft.AppBar(
            toolbar_height=72,
            bgcolor=CARD,
            elevation=0,
            title=ft.Row(
                controls=[
                    ft.Container(
                        width=38,
                        height=38,
                        border_radius=12,
                        bgcolor=ft.Colors.with_opacity(0.12, PRIMARY),
                        alignment=ft.alignment.center,
                        content=ft.Icon(ft.Icons.RESTAURANT_MENU_ROUNDED, color=PRIMARY, size=20),
                    ),
                    ft.Column(
                        controls=[
                            ft.Text("饮食助手桌面端", size=20, weight=ft.FontWeight.BOLD, color=TEXT),
                            ft.Text("安心 · 营养 · 美味", size=12, color=MUTED),
                        ],
                        spacing=1,
                    ),
                ],
                spacing=12,
            ),
            actions=[
                ft.Container(
                    width=320,
                    content=ft.TextField(
                        hint_text="搜索食谱、食材、记录或知识内容",
                        border_radius=16,
                        dense=True,
                        filled=True,
                        bgcolor=ft.Colors.GREY_50,
                        border_color=BORDER,
                        prefix_icon=ft.Icons.SEARCH_ROUNDED,
                    ),
                ),
                ft.IconButton(icon=ft.Icons.NOTIFICATIONS_NONE_ROUNDED),
                ft.CircleAvatar(content=ft.Text("ZH"), radius=18, bgcolor=ft.Colors.GREEN_100),
                ft.Container(width=12),
            ],
        )

        self.layout = ft.Row(
            controls=[
                self.left_sidebar(),
                ft.VerticalDivider(width=1, color=BORDER),
                ft.Container(expand=1, padding=20, content=self.content_host),
                ft.Container(width=320, padding=ft.padding.only(top=20, right=20, bottom=20), content=right_side_panel()),
            ],
            expand=True,
            spacing=0,
        )

        self.page.add(self.layout)

    def left_sidebar(self):
        self.nav_column.controls = self.build_nav_items()
        return ft.Container(
            width=250,
            bgcolor=CARD,
            padding=20,
            content=ft.Column(
                controls=[
                    ft.Text("功能导航", size=13, color=MUTED, weight=ft.FontWeight.W_600),
                    ft.Container(height=8),
                    self.nav_column,
                    ft.Container(expand=True),
                    ft.Container(
                        border=ft.border.all(1, BORDER),
                        border_radius=18,
                        padding=16,
                        bgcolor=ft.Colors.with_opacity(0.08, PRIMARY),
                        content=ft.Column(
                            controls=[
                                ft.Text("当前定位", size=12, color=MUTED),
                                ft.Text("桌面端 MVP", size=16, weight=ft.FontWeight.BOLD, color=TEXT),
                                ft.Text("先完成食谱生成、记录、数据库三条主链路。", size=12, color=ft.Colors.BLUE_GREY_700),
                            ],
                            spacing=6,
                        ),
                    )
                ],
                expand=True,
            ),
        )

    def build_nav_items(self):
        items = [
            ("dashboard", ft.Icons.DASHBOARD_OUTLINED, "项目总览"),
            ("recipe", ft.Icons.AUTO_AWESOME_OUTLINED, "食谱生成"),
            ("database", ft.Icons.STORAGE_OUTLINED, "数据库服务"),
            ("network", ft.Icons.LANGUAGE_ROUNDED, "网络服务"),
            ("education", ft.Icons.MENU_BOOK_OUTLINED, "知识科普"),
            ("record", ft.Icons.EDIT_NOTE_ROUNDED, "饮食记录与评价"),
            ("settings", ft.Icons.SETTINGS_OUTLINED, "设置"),
        ]
        return [
            NavItem(
                icon=i[1],
                label=i[2],
                selected=self.current_tab == i[0],
                on_click=lambda e, key=i[0]: self.switch_tab(key),
            )
            for i in items
        ]

    def switch_tab(self, tab_key):
        self.current_tab = tab_key
        self.nav_column.controls = self.build_nav_items()
        self.content_host.content = self.build_main_content(tab_key)
        self.page.update()

    def build_main_content(self, tab_key):
        if tab_key == "dashboard":
            return ft.Column(
                controls=[
                    ft.ResponsiveRow(
                        controls=[
                            ft.Container(col={"sm": 12, "md": 4}, content=stat_chip(ft.Icons.RESTAURANT_MENU, "今日食谱", "3 套候选")),
                            ft.Container(col={"sm": 12, "md": 4}, content=stat_chip(ft.Icons.DATA_OBJECT_OUTLINED, "本地条目", "1,284", color=ft.Colors.BLUE_500)),
                            ft.Container(col={"sm": 12, "md": 4}, content=stat_chip(ft.Icons.ARTICLE_OUTLINED, "科普更新", "12 条", color=ft.Colors.ORANGE_500)),
                        ]
                    ),
                    ft.Container(height=18),
                    ft.Row(
                        controls=[
                            SectionCard("食谱生成流程", "对应项目图中的 Agent 链路", recipe_pipeline_view(), expand=2),
                            ft.Container(width=16),
                            SectionCard(
                                "产品定位",
                                "围绕三项核心诉求组织 UI",
                                ft.Column(
                                    controls=[
                                        ft.Text("• 吃得安心：安全信息、食材判断、时事提醒", size=13),
                                        ft.Text("• 吃得营养：摄入分析、营养建议、食谱平衡", size=13),
                                        ft.Text("• 吃得美味：菜谱教学、餐馆推荐、速食指南", size=13),
                                    ],
                                    spacing=10,
                                ),
                                expand=1,
                            ),
                        ],
                        expand=True,
                        alignment=ft.MainAxisAlignment.START,
                        vertical_alignment=ft.CrossAxisAlignment.START,
                    ),
                ],
                scroll=ft.ScrollMode.AUTO,
                expand=True,
            )

        if tab_key == "recipe":
            return ft.Column(
                controls=[
                    SectionCard(
                        "食谱生成工作台",
                        "建议作为桌面端最高频页面",
                        ft.Column(
                            controls=[
                                ft.ResponsiveRow(
                                    controls=[
                                        ft.Container(col={"sm": 12, "md": 4}, content=ft.TextField(label="用户目标", hint_text="减脂 / 增肌 / 控糖 / 日常均衡")),
                                        ft.Container(col={"sm": 12, "md": 4}, content=ft.TextField(label="饮食偏好", hint_text="中餐 / 健身餐 / 清淡 / 高蛋白")),
                                        ft.Container(col={"sm": 12, "md": 4}, content=ft.TextField(label="禁忌", hint_text="过敏原 / 不吃辣 / 乳糖不耐")),
                                    ]
                                ),
                                ft.ResponsiveRow(
                                    controls=[
                                        ft.Container(col={"sm": 12, "md": 3}, content=ft.TextField(label="热量目标", suffix_text="kcal")),
                                        ft.Container(col={"sm": 12, "md": 3}, content=ft.TextField(label="蛋白质", suffix_text="g")),
                                        ft.Container(col={"sm": 12, "md": 3}, content=ft.TextField(label="脂肪", suffix_text="g")),
                                        ft.Container(col={"sm": 12, "md": 3}, content=ft.TextField(label="碳水", suffix_text="g")),
                                    ]
                                ),
                                ft.Row(
                                    controls=[
                                        ft.FilledButton("生成食谱", icon=ft.Icons.AUTO_AWESOME),
                                        ft.OutlinedButton("质量检验", icon=ft.Icons.FACT_CHECK_OUTLINED),
                                        ft.OutlinedButton("保存模板", icon=ft.Icons.BOOKMARK_BORDER_ROUNDED),
                                    ]
                                ),
                            ],
                            spacing=16,
                        ),
                    ),
                    ft.Container(height=16),
                    ft.Row(
                        controls=[
                            SectionCard("Agent 流程", content=recipe_pipeline_view(), expand=1),
                            ft.Container(width=16),
                            SectionCard(
                                "生成结果预览",
                                content=ft.Column(
                                    controls=[
                                        ft.ListTile(title=ft.Text("早餐"), subtitle=ft.Text("燕麦牛奶杯 + 水煮蛋 + 香蕉")),
                                        ft.ListTile(title=ft.Text("午餐"), subtitle=ft.Text("香煎鸡胸肉 + 糙米饭 + 西兰花")),
                                        ft.ListTile(title=ft.Text("晚餐"), subtitle=ft.Text("番茄牛肉意面 + 生菜沙拉")),
                                        ft.Divider(height=1),
                                        ft.Text("支持用户提出修改建议，例如：增加中式菜品、降低晚餐热量、替换牛奶。", size=12, color=MUTED),
                                    ],
                                    spacing=4,
                                ),
                                expand=1,
                            ),
                        ],
                        expand=True,
                        vertical_alignment=ft.CrossAxisAlignment.START,
                    ),
                ],
                scroll=ft.ScrollMode.AUTO,
                expand=True,
            )

        if tab_key == "database":
            return ft.Column(
                controls=[
                    SectionCard("数据库服务", "检索、缓存、归档、标签体系", database_panel()),
                    ft.Container(height=16),
                    SectionCard(
                        "数据层建议",
                        content=ft.Column(
                            controls=[
                                ft.Text("1. 在线数据源用于初始查询。", size=13),
                                ft.Text("2. 本地 SQLite / JSON 用于缓存与离线查询。", size=13),
                                ft.Text("3. 用户行为数据单独建表，便于后续个性化推荐。", size=13),
                                ft.Text("4. 中国食物成分表可后续补为独立数据库模块。", size=13),
                            ],
                            spacing=10,
                        ),
                    ),
                ],
                scroll=ft.ScrollMode.AUTO,
                expand=True,
            )

        if tab_key == "network":
            return ft.Column(
                controls=[
                    SectionCard("网络服务", "菜谱教学、餐馆推荐、速食购买指南", content_recommend_panel()),
                    ft.Container(height=16),
                    SectionCard(
                        "实现建议",
                        content=ft.Column(
                            controls=[
                                ft.Text("• 将爬虫与 UI 解耦，避免阻塞桌面界面。", size=13),
                                ft.Text("• 推荐结果统一映射为卡片流，方便多来源扩展。", size=13),
                                ft.Text("• 后期可加入收藏、评分、场景标签与排序规则。", size=13),
                            ],
                            spacing=10,
                        ),
                    ),
                ],
                scroll=ft.ScrollMode.AUTO,
                expand=True,
            )

        if tab_key == "education":
            return ft.Column(
                controls=[
                    SectionCard("食品安全与营养科普", "专业内容用更通俗的方式组织", education_feed_panel()),
                    ft.Container(height=16),
                    SectionCard(
                        "内容呈现方式",
                        content=ft.Column(
                            controls=[
                                ft.Text("• 顶部放热点卡片，便于快速获取更新。", size=13),
                                ft.Text("• 中部放专题栏目，例如“减脂误区”“食品添加剂怎么看”。", size=13),
                                ft.Text("• 底部提供可执行建议，避免只有概念说明。", size=13),
                            ],
                            spacing=10,
                        ),
                    ),
                ],
                scroll=ft.ScrollMode.AUTO,
                expand=True,
            )

        if tab_key == "record":
            return ft.Column(
                controls=[
                    SectionCard("个人饮食信息记录及评价", "建议设为首页重要模块之一", diet_record_panel()),
                ],
                scroll=ft.ScrollMode.AUTO,
                expand=True,
            )

        return ft.Column(
            controls=[
                SectionCard(
                    "设置",
                    content=ft.Column(
                        controls=[
                            ft.Switch(label="浅色模式", value=True),
                            ft.Switch(label="启用本地缓存", value=True),
                            ft.Switch(label="启用推荐更新提醒", value=False),
                        ],
                        spacing=12,
                    ),
                )
            ],
            expand=True,
        )


def main(page: ft.Page):
    DashboardApp(page)


if __name__ == "__main__":
    ft.app(target=main)
