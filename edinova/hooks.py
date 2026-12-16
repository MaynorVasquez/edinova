app_name = "edinova"
app_title = "Edinova"
app_publisher = "Maynor Vasquez"
app_description = "Consumo de ordenes de venta por parte de walmart"
app_email = "vasquez158@gmail.com"
app_license = "mit"

add_to_apps_screen = [
    {
        "name": "edinova",
        "title": "Edinova",
        "route": "/desk/edinova/edinova",
        "has_permission": "edinova.permissions.has_app_permission",
    },
]

fixtures = [
    {
        "dt": "Custom Field",
        "filters": [
            ["name", "in", [
                "Sales Order Item-custom_precio_walmart",
                "Sales Order Item-custom_diferencia_precio",
                "Sales Order-custom_gln",           # <- nuevo
                "Item-custom_ean"
            ]]
        ]
    }
]

# Apps
# ------------------

required_apps = ["erpnext"]

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "edinova",
# 		"logo": "/assets/edinova/logo.png",
# 		"title": "Edinova",
# 		"route": "/edinova",
# 		"has_permission": "edinova.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/edinova/css/edinova.css"
# app_include_js = "/assets/edinova/js/edinova.js"

# include js, css files in header of web template
# web_include_css = "/assets/edinova/css/edinova.css"
# web_include_js = "/assets/edinova/js/edinova.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "edinova/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "edinova/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "edinova.utils.jinja_methods",
# 	"filters": "edinova.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "edinova.install.before_install"
# after_install = "edinova.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "edinova.uninstall.before_uninstall"
# after_uninstall = "edinova.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "edinova.utils.before_app_install"
# after_app_install = "edinova.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "edinova.utils.before_app_uninstall"
# after_app_uninstall = "edinova.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "edinova.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"edinova.tasks.all"
# 	],
# 	"daily": [
# 		"edinova.tasks.daily"
# 	],
# 	"hourly": [
# 		"edinova.tasks.hourly"
# 	],
# 	"weekly": [
# 		"edinova.tasks.weekly"
# 	],
# 	"monthly": [
# 		"edinova.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "edinova.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "edinova.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "edinova.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["edinova.utils.before_request"]
# after_request = ["edinova.utils.after_request"]

# Job Events
# ----------
# before_job = ["edinova.utils.before_job"]
# after_job = ["edinova.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"edinova.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }
