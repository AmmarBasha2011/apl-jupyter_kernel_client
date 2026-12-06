"""مولّد تلقائياً — مكتبة jupyter_kernel_client لـ APL.

مكتبة jupyter_kernel_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jupyter_kernel_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JUPYTER_KERNEL_CLIENT_FUNCS = {
    "جوبيتير_كيرنيل_كلينت_سجل_جلب_لوجير": "jupyter_kernel_client.log.get_logger",
    "جوبيتير_كيرنيل_كلينت_سنيبيتس_سنيبيتس_ريجيستري": "jupyter_kernel_client.snippets.SnippetsRegistry",
    "جوبيتير_كيرنيل_كلينت_سنيبيتس_سنيبيتس_ريجيستري_جلب_جلب_فاريابل": "jupyter_kernel_client.snippets.SnippetsRegistry.get_get_variable",
    "جوبيتير_كيرنيل_كلينت_سنيبيتس_سنيبيتس_ريجيستري_جلب_جلب_فاريابل_ميميتيبيس": "jupyter_kernel_client.snippets.SnippetsRegistry.get_get_variable_mimetypes",
    "جوبيتير_كيرنيل_كلينت_سنيبيتس_سنيبيتس_ريجيستري_جلب_ضبط_فاريابل": "jupyter_kernel_client.snippets.SnippetsRegistry.get_set_variable",
    "جوبيتير_كيرنيل_كلينت_سنيبيتس_سنيبيتس_ريجيستري_جلب_قائمة_فاريابليس": "jupyter_kernel_client.snippets.SnippetsRegistry.get_list_variables",
    "جوبيتير_كيرنيل_كلينت_سنيبيتس_سنيبيتس_ريجيستري_ريجيستير": "jupyter_kernel_client.snippets.SnippetsRegistry.register",
    "جوبيتير_كيرنيل_كلينت_سنيبيتس_لانجواج_سنيبيتس": "jupyter_kernel_client.snippets.LanguageSnippets",
    "جوبيتير_كيرنيل_كلينت_شيل_WS_تيرمينال_ينتيراكتيف_شيل": "jupyter_kernel_client.shell.WSTerminalInteractiveShell",
    "جوبيتير_كيرنيل_كلينت_شيل_WS_تيرمينال_ينتيراكتيف_شيل_شو_بانير": "jupyter_kernel_client.shell.WSTerminalInteractiveShell.show_banner",
    "جوبيتير_كيرنيل_كلينت_شيل_WS_تيرمينال_ينتيراكتيف_شيل_مينلوب": "jupyter_kernel_client.shell.WSTerminalInteractiveShell.mainloop",
    "جوبيتير_كيرنيل_كلينت_كلينت_اوتبوت_هوك": "jupyter_kernel_client.client.output_hook",
    "جوبيتير_كيرنيل_كلينت_كلينت_جوبيتير_كيرنيل_كلينت": "jupyter_kernel_client.client.JupyterKernelClient",
    "جوبيتير_كيرنيل_كلينت_كلينت_جوبيتير_كيرنيل_كلينت_إيقاف": "jupyter_kernel_client.client.JupyterKernelClient.stop",
    "جوبيتير_كيرنيل_كلينت_كلينت_جوبيتير_كيرنيل_كلينت_بدء": "jupyter_kernel_client.client.JupyterKernelClient.start",
    "جوبيتير_كيرنيل_كلينت_كلينت_جوبيتير_كيرنيل_كلينت_جلب_فاريابل": "jupyter_kernel_client.client.JupyterKernelClient.get_variable",
    "جوبيتير_كيرنيل_كلينت_كلينت_جوبيتير_كيرنيل_كلينت_جلب_فاريابل_ميميتيبيس": "jupyter_kernel_client.client.JupyterKernelClient.get_variable_mimetypes",
    "جوبيتير_كيرنيل_كلينت_كلينت_جوبيتير_كيرنيل_كلينت_ريستارت": "jupyter_kernel_client.client.JupyterKernelClient.restart",
    "جوبيتير_كيرنيل_كلينت_كلينت_جوبيتير_كيرنيل_كلينت_ضبط_فاريابل": "jupyter_kernel_client.client.JupyterKernelClient.set_variable",
    "جوبيتير_كيرنيل_كلينت_كلينت_جوبيتير_كيرنيل_كلينت_قائمة_فاريابليس": "jupyter_kernel_client.client.JupyterKernelClient.list_variables",
    "جوبيتير_كيرنيل_كلينت_كلينت_جوبيتير_كيرنيل_كلينت_قائمة_كيرنيلس": "jupyter_kernel_client.client.JupyterKernelClient.list_kernels",
    "جوبيتير_كيرنيل_كلينت_كلينت_جوبيتير_كيرنيل_كلينت_هل_اليف": "jupyter_kernel_client.client.JupyterKernelClient.is_alive",
    "جوبيتير_كيرنيل_كلينت_كلينت_جوبيتير_كيرنيل_كلينت_يكسيكوت": "jupyter_kernel_client.client.JupyterKernelClient.execute",
    "جوبيتير_كيرنيل_كلينت_كلينت_جوبيتير_كيرنيل_كلينت_يكسيكوت_ينتيراكتيف": "jupyter_kernel_client.client.JupyterKernelClient.execute_interactive",
    "جوبيتير_كيرنيل_كلينت_كلينت_جوبيتير_كيرنيل_كلينت_ينتيروبت": "jupyter_kernel_client.client.JupyterKernelClient.interrupt",
    "جوبيتير_كيرنيل_كلينت_كونسوليب_كونسول_اب": "jupyter_kernel_client.konsoleapp.KonsoleApp",
    "جوبيتير_كيرنيل_كلينت_كونسوليب_كونسول_اب_بدء": "jupyter_kernel_client.konsoleapp.KonsoleApp.start",
    "جوبيتير_كيرنيل_كلينت_كونسوليب_كونسول_اب_هاندل_سيجينت": "jupyter_kernel_client.konsoleapp.KonsoleApp.handle_sigint",
    "جوبيتير_كيرنيل_كلينت_كونسوليب_كونسول_اب_ينيت_بانير": "jupyter_kernel_client.konsoleapp.KonsoleApp.init_banner",
    "جوبيتير_كيرنيل_كلينت_كونسوليب_كونسول_اب_ينيت_شيل": "jupyter_kernel_client.konsoleapp.KonsoleApp.init_shell",
    "جوبيتير_كيرنيل_كلينت_كونسوليب_كونسول_اب_ينيت_كيرنيل_كلينت": "jupyter_kernel_client.konsoleapp.KonsoleApp.init_kernel_client",
    "جوبيتير_كيرنيل_كلينت_كونسوليب_كونسول_اب_ينيت_كيرنيل_ماناجير": "jupyter_kernel_client.konsoleapp.KonsoleApp.init_kernel_manager",
    "جوبيتير_كيرنيل_كلينت_كونسوليب_كونسول_اب_ينيتياليز": "jupyter_kernel_client.konsoleapp.KonsoleApp.initialize",
    "جوبيتير_كيرنيل_كلينت_ماناجير_فيتش": "jupyter_kernel_client.manager.fetch",
    "جوبيتير_كيرنيل_كلينت_ماناجير_كيرنيل_هتب_ماناجير": "jupyter_kernel_client.manager.KernelHttpManager",
    "جوبيتير_كيرنيل_كلينت_ماناجير_كيرنيل_هتب_ماناجير_بدء_كيرنيل": "jupyter_kernel_client.manager.KernelHttpManager.start_kernel",
    "جوبيتير_كيرنيل_كلينت_ماناجير_كيرنيل_هتب_ماناجير_ريستارت_كيرنيل": "jupyter_kernel_client.manager.KernelHttpManager.restart_kernel",
    "جوبيتير_كيرنيل_كلينت_ماناجير_كيرنيل_هتب_ماناجير_ريفريش_موديل": "jupyter_kernel_client.manager.KernelHttpManager.refresh_model",
    "جوبيتير_كيرنيل_كلينت_ماناجير_كيرنيل_هتب_ماناجير_سيجنال_كيرنيل": "jupyter_kernel_client.manager.KernelHttpManager.signal_kernel",
    "جوبيتير_كيرنيل_كلينت_ماناجير_كيرنيل_هتب_ماناجير_شوتدون_كيرنيل": "jupyter_kernel_client.manager.KernelHttpManager.shutdown_kernel",
    "جوبيتير_كيرنيل_كلينت_ماناجير_كيرنيل_هتب_ماناجير_قائمة_كيرنيلس": "jupyter_kernel_client.manager.KernelHttpManager.list_kernels",
    "جوبيتير_كيرنيل_كلينت_ماناجير_كيرنيل_هتب_ماناجير_كلينوب_ريساورسيس": "jupyter_kernel_client.manager.KernelHttpManager.cleanup_resources",
    "جوبيتير_كيرنيل_كلينت_ماناجير_كيرنيل_هتب_ماناجير_هل_اليف": "jupyter_kernel_client.manager.KernelHttpManager.is_alive",
    "جوبيتير_كيرنيل_كلينت_ماناجير_كيرنيل_هتب_ماناجير_ينتيروبت_كيرنيل": "jupyter_kernel_client.manager.KernelHttpManager.interrupt_kernel",
    "جوبيتير_كيرنيل_كلينت_موديلس_فاريابل_ديسكريبتيون": "jupyter_kernel_client.models.VariableDescription",
    "جوبيتير_كيرنيل_كلينت_وتيلس_تز_UTC": "jupyter_kernel_client.utils.tzUTC",
    "جوبيتير_كيرنيل_كلينت_وتيلس_تز_UTC_دست": "jupyter_kernel_client.utils.tzUTC.dst",
    "جوبيتير_كيرنيل_كلينت_وتيلس_تز_UTC_وتكوفسيت": "jupyter_kernel_client.utils.tzUTC.utcoffset",
    "جوبيتير_كيرنيل_كلينت_وتيلس_جلب_ميميبوندل_نص": "jupyter_kernel_client.utils.get_mimebundle_text",
    "جوبيتير_كيرنيل_كلينت_وتيلس_ديسيرياليز_مسج_فروم_وس_افتراضي": "jupyter_kernel_client.utils.deserialize_msg_from_ws_default",
    "جوبيتير_كيرنيل_كلينت_وتيلس_ديسيرياليز_مسج_فروم_وس_ف_1": "jupyter_kernel_client.utils.deserialize_msg_from_ws_v1",
    "جوبيتير_كيرنيل_كلينت_وتيلس_سيرياليز_مسج_إلى_وس_افتراضي": "jupyter_kernel_client.utils.serialize_msg_to_ws_default",
    "جوبيتير_كيرنيل_كلينت_وتيلس_سيرياليز_مسج_إلى_وس_جسون": "jupyter_kernel_client.utils.serialize_msg_to_ws_json",
    "جوبيتير_كيرنيل_كلينت_وتيلس_سيرياليز_مسج_إلى_وس_ف_1": "jupyter_kernel_client.utils.serialize_msg_to_ws_v1",
    "جوبيتير_كيرنيل_كلينت_وتيلس_وتكنو": "jupyter_kernel_client.utils.utcnow",
    "جوبيتير_كيرنيل_كلينت_وتيلس_ورل_مسار_اربط": "jupyter_kernel_client.utils.url_path_join",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_HBWS_تشانيل": "jupyter_kernel_client.wsclient.HBWSChannel",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_HBWS_تشانيل_باوس": "jupyter_kernel_client.wsclient.HBWSChannel.pause",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_HBWS_تشانيل_هل_بيتينج": "jupyter_kernel_client.wsclient.HBWSChannel.is_beating",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_HBWS_تشانيل_ونباوس": "jupyter_kernel_client.wsclient.HBWSChannel.unpause",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_WS_تشانيل": "jupyter_kernel_client.wsclient.WSChannel",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_WS_تشانيل_إيقاف": "jupyter_kernel_client.wsclient.WSChannel.stop",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_WS_تشانيل_بدء": "jupyter_kernel_client.wsclient.WSChannel.start",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_WS_تشانيل_جلب_مسج": "jupyter_kernel_client.wsclient.WSChannel.get_msg",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_WS_تشانيل_جلب_مسجس": "jupyter_kernel_client.wsclient.WSChannel.get_msgs",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_WS_تشانيل_سيند": "jupyter_kernel_client.wsclient.WSChannel.send",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_WS_تشانيل_مسج_ريدي": "jupyter_kernel_client.wsclient.WSChannel.msg_ready",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_WS_تشانيل_هل_اليف": "jupyter_kernel_client.wsclient.WSChannel.is_alive",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_WS_سيسيون": "jupyter_kernel_client.wsclient.WSSession",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_WS_سيسيون_ديسيرياليز": "jupyter_kernel_client.wsclient.WSSession.deserialize",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_WS_سيسيون_ريكف": "jupyter_kernel_client.wsclient.WSSession.recv",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_WS_سيسيون_سيرياليز": "jupyter_kernel_client.wsclient.WSSession.serialize",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_WS_سيسيون_سيند": "jupyter_kernel_client.wsclient.WSSession.send",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_WS_سيسيون_سيند_راو": "jupyter_kernel_client.wsclient.WSSession.send_raw",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_جوبيتير_سوبروتوكول": "jupyter_kernel_client.wsclient.JupyterSubprotocol",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_كيرنيل_ويب_سوكيت_كلينت": "jupyter_kernel_client.wsclient.KernelWebSocketClient",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_كيرنيل_ويب_سوكيت_كلينت_إيقاف_تشانيلس": "jupyter_kernel_client.wsclient.KernelWebSocketClient.stop_channels",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_كيرنيل_ويب_سوكيت_كلينت_انتظار_فور_ريدي": "jupyter_kernel_client.wsclient.KernelWebSocketClient.wait_for_ready",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_كيرنيل_ويب_سوكيت_كلينت_بدء_تشانيلس": "jupyter_kernel_client.wsclient.KernelWebSocketClient.start_channels",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_كيرنيل_ويب_سوكيت_كلينت_جلب_ستدين_مسج": "jupyter_kernel_client.wsclient.KernelWebSocketClient.get_stdin_msg",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_كيرنيل_ويب_سوكيت_كلينت_جلب_شيل_مسج": "jupyter_kernel_client.wsclient.KernelWebSocketClient.get_shell_msg",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_كيرنيل_ويب_سوكيت_كلينت_جلب_كونترول_مسج": "jupyter_kernel_client.wsclient.KernelWebSocketClient.get_control_msg",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_كيرنيل_ويب_سوكيت_كلينت_جلب_يوبوب_مسج": "jupyter_kernel_client.wsclient.KernelWebSocketClient.get_iopub_msg",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_كيرنيل_ويب_سوكيت_كلينت_شوتدون": "jupyter_kernel_client.wsclient.KernelWebSocketClient.shutdown",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_كيرنيل_ويب_سوكيت_كلينت_كوم_معلومات": "jupyter_kernel_client.wsclient.KernelWebSocketClient.comm_info",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_كيرنيل_ويب_سوكيت_كلينت_كومبليت": "jupyter_kernel_client.wsclient.KernelWebSocketClient.complete",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_كيرنيل_ويب_سوكيت_كلينت_كيرنيل_معلومات": "jupyter_kernel_client.wsclient.KernelWebSocketClient.kernel_info",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_كيرنيل_ويب_سوكيت_كلينت_كيرنيل_معلومات_ينتيراكتيف": "jupyter_kernel_client.wsclient.KernelWebSocketClient.kernel_info_interactive",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_كيرنيل_ويب_سوكيت_كلينت_هل_اليف": "jupyter_kernel_client.wsclient.KernelWebSocketClient.is_alive",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_كيرنيل_ويب_سوكيت_كلينت_هل_كومبليت": "jupyter_kernel_client.wsclient.KernelWebSocketClient.is_complete",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_كيرنيل_ويب_سوكيت_كلينت_هيستوري": "jupyter_kernel_client.wsclient.KernelWebSocketClient.history",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_كيرنيل_ويب_سوكيت_كلينت_يكسيكوت": "jupyter_kernel_client.wsclient.KernelWebSocketClient.execute",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_كيرنيل_ويب_سوكيت_كلينت_يكسيكوت_ينتيراكتيف": "jupyter_kernel_client.wsclient.KernelWebSocketClient.execute_interactive",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_كيرنيل_ويب_سوكيت_كلينت_ينبوت": "jupyter_kernel_client.wsclient.KernelWebSocketClient.input",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_كيرنيل_ويب_سوكيت_كلينت_ينسبيكت": "jupyter_kernel_client.wsclient.KernelWebSocketClient.inspect",
    "جوبيتير_كيرنيل_كلينت_ينتيرفاسيس_I_جوبيتير_كيرنيل_كلينت": "jupyter_kernel_client.interfaces.IJupyterKernelClient",
    "جوبيتير_كيرنيل_كلينت_ينتيرفاسيس_I_جوبيتير_كيرنيل_كلينت_إيقاف": "jupyter_kernel_client.interfaces.IJupyterKernelClient.stop",
    "جوبيتير_كيرنيل_كلينت_ينتيرفاسيس_I_جوبيتير_كيرنيل_كلينت_بدء": "jupyter_kernel_client.interfaces.IJupyterKernelClient.start",
    "جوبيتير_كيرنيل_كلينت_ينتيرفاسيس_I_جوبيتير_كيرنيل_كلينت_جلب_فاريابل": "jupyter_kernel_client.interfaces.IJupyterKernelClient.get_variable",
    "جوبيتير_كيرنيل_كلينت_ينتيرفاسيس_I_جوبيتير_كيرنيل_كلينت_جلب_فاريابل_ميميتيبيس": "jupyter_kernel_client.interfaces.IJupyterKernelClient.get_variable_mimetypes",
    "جوبيتير_كيرنيل_كلينت_ينتيرفاسيس_I_جوبيتير_كيرنيل_كلينت_ريستارت": "jupyter_kernel_client.interfaces.IJupyterKernelClient.restart",
    "جوبيتير_كيرنيل_كلينت_ينتيرفاسيس_I_جوبيتير_كيرنيل_كلينت_ضبط_فاريابل": "jupyter_kernel_client.interfaces.IJupyterKernelClient.set_variable",
    "جوبيتير_كيرنيل_كلينت_ينتيرفاسيس_I_جوبيتير_كيرنيل_كلينت_قائمة_فاريابليس": "jupyter_kernel_client.interfaces.IJupyterKernelClient.list_variables",
    "جوبيتير_كيرنيل_كلينت_ينتيرفاسيس_I_جوبيتير_كيرنيل_كلينت_قائمة_كيرنيلس": "jupyter_kernel_client.interfaces.IJupyterKernelClient.list_kernels",
    "جوبيتير_كيرنيل_كلينت_ينتيرفاسيس_I_جوبيتير_كيرنيل_كلينت_هل_اليف": "jupyter_kernel_client.interfaces.IJupyterKernelClient.is_alive",
    "جوبيتير_كيرنيل_كلينت_ينتيرفاسيس_I_جوبيتير_كيرنيل_كلينت_يكسيكوت": "jupyter_kernel_client.interfaces.IJupyterKernelClient.execute",
    "جوبيتير_كيرنيل_كلينت_ينتيرفاسيس_I_جوبيتير_كيرنيل_كلينت_يكسيكوت_ينتيراكتيف": "jupyter_kernel_client.interfaces.IJupyterKernelClient.execute_interactive",
    "جوبيتير_كيرنيل_كلينت_ينتيرفاسيس_I_جوبيتير_كيرنيل_كلينت_ينتيروبت": "jupyter_kernel_client.interfaces.IJupyterKernelClient.interrupt",
}

JUPYTER_KERNEL_CLIENT_CONSTS = {
    "جوبيتير_كيرنيل_كلينت_كلينت_ريكويست_مهلة": "jupyter_kernel_client.client.REQUEST_TIMEOUT",
    "جوبيتير_كيرنيل_كلينت_كونستانتس_ريكويست_مهلة": "jupyter_kernel_client.constants.REQUEST_TIMEOUT",
    "جوبيتير_كيرنيل_كلينت_ماناجير_ريكويست_مهلة": "jupyter_kernel_client.manager.REQUEST_TIMEOUT",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_ريكويست_مهلة": "jupyter_kernel_client.wsclient.REQUEST_TIMEOUT",
    "جوبيتير_كيرنيل_كلينت_وسكلينت_كيرنيل_ويب_سوكيت_كلينت_افتراضي_ينتيروبت_WAIT": "jupyter_kernel_client.wsclient.KernelWebSocketClient.DEFAULT_INTERRUPT_WAIT",
}

IMPORT_MODULES = ['jupyter_kernel_client', 'jupyter_kernel_client.client', 'jupyter_kernel_client.constants', 'jupyter_kernel_client.interfaces', 'jupyter_kernel_client.konsoleapp', 'jupyter_kernel_client.log', 'jupyter_kernel_client.manager', 'jupyter_kernel_client.models', 'jupyter_kernel_client.shell', 'jupyter_kernel_client.snippets', 'jupyter_kernel_client.utils', 'jupyter_kernel_client.wsclient']
IMPORT_CHECK = r"(?<![\w.])(?:jupyter_kernel_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JUPYTER_KERNEL_CLIENT_HELP = [
    "# jupyter_kernel_client - مكتبة jupyter_kernel_client للغة APL",
]

_JUPYTER_KERNEL_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jupyter_kernel_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JUPYTER_KERNEL_CLIENT_CONSTS:
        return JUPYTER_KERNEL_CLIENT_CONSTS[word]
    if word in JUPYTER_KERNEL_CLIENT_FUNCS:
        return JUPYTER_KERNEL_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JUPYTER_KERNEL_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JUPYTER_KERNEL_CLIENT_TOKEN.sub(_jupyter_kernel_client_replace, text)
