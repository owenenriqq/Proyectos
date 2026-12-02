"""Workers QThread reutilizables para operaciones de adaptadores y diagnóstico de red."""

from __future__ import annotations

import threading
from typing import Any, Callable

from PyQt6.QtCore import QObject, QThread, pyqtSignal

from src.modules.network import net_tasks


class AdapterRefreshWorker(QThread):
    """Consulta la lista de adaptadores de red de Windows en segundo plano."""

    adapters_ready = pyqtSignal(list)
    failed = pyqtSignal(str)

    def run(self) -> None:
        try:
            adapters = net_tasks.list_network_adapters()
            self.adapters_ready.emit(adapters)
        except Exception as exc:
            self.failed.emit(net_tasks.format_task_exception(exc))


class ConnectivityCheckWorker(QThread):
    """Verifica conectividad externa y resolución DNS para el indicador de red."""

    status_ready = pyqtSignal(dict)

    def __init__(self, timeout: float = 2.0) -> None:
        super().__init__()
        self._timeout = timeout

    def run(self) -> None:
        try:
            result = net_tasks.check_internet_connectivity(timeout=self._timeout)
        except Exception:
            result = {"online": False, "host": "", "latency_ms": None, "dns_ok": False}
        self.status_ready.emit(result)


class NetworkTaskWorker(QThread):
    """Ejecuta una tarea administrativa de red en segundo plano."""

    log_message = pyqtSignal(str)
    finished_success = pyqtSignal(str)
    failed = pyqtSignal(str)

    def __init__(self, fn: Callable[..., str], *args: Any, **kwargs: Any) -> None:
        super().__init__()
        self._fn = fn
        self._args = args
        self._kwargs = kwargs

    def run(self) -> None:
        try:
            result_msg = self._fn(*self._args, log=self.log_message.emit, **self._kwargs)
            self.finished_success.emit(result_msg or "Operación completada.")
        except Exception as exc:
            msg = net_tasks.format_task_exception(exc)
            self.log_message.emit(f"[ERROR] {msg}")
            self.failed.emit(msg)


class PingStreamWorker(QThread):
    """Worker QThread que transmite la salida de ping (-n / -t) línea por línea."""

    line_received = pyqtSignal(str)
    log_message = pyqtSignal(str)
    finished_code = pyqtSignal(int)
    failed = pyqtSignal(str)

    def __init__(
        self,
        target: str,
        count: int = 4,
        continuous: bool = False,
        parent: QObject | None = None,
    ) -> None:
        super().__init__(parent)
        self._target = target
        self._count = count
        self._continuous = continuous
        self._stop_event = threading.Event()

    def stop(self) -> None:
        """Solicita la detención limpia del proceso ping activo."""
        self._stop_event.set()

    def run(self) -> None:
        try:
            code = net_tasks.stream_ping(
                self._target,
                count=self._count,
                continuous=self._continuous,
                line_cb=self.line_received.emit,
                stop_event=self._stop_event,
                log=self.log_message.emit,
            )
            self.finished_code.emit(code)
        except Exception as exc:
            msg = f"Error al ejecutar ping hacia {self._target}: {net_tasks.format_task_exception(exc)}"
            self.log_message.emit(f"[ERROR] {msg}")
            self.failed.emit(msg)


class DiagnosticWorker(QThread):
    """Ejecuta pruebas de diagnóstico de red y emite la salida textual completa."""

    log_message = pyqtSignal(str)
    output_ready = pyqtSignal(str)
    failed = pyqtSignal(str)

    def __init__(self, fn: Callable[..., str], *args: Any, **kwargs: Any) -> None:
        super().__init__()
        self._fn = fn
        self._args = args
        self._kwargs = kwargs

    def run(self) -> None:
        try:
            output = self._fn(*self._args, log=self.log_message.emit, **self._kwargs)
            self.output_ready.emit(output or "")
        except Exception as exc:
            msg = net_tasks.format_task_exception(exc)
            self.log_message.emit(f"[ERROR] {msg}")
            self.failed.emit(msg)


class PingStreamWorker(QThread):
    """Worker QThread que transmite la salida de ping (-n / -t) línea por línea."""

    line_received = pyqtSignal(str)
    log_message = pyqtSignal(str)
    finished_code = pyqtSignal(int)
    failed = pyqtSignal(str)

    def __init__(
        self,
        target: str,
        count: int = 4,
        continuous: bool = False,
        parent: QObject | None = None,
    ) -> None:
        super().__init__(parent)
        self._target = target
        self._count = count
        self._continuous = continuous
        self._stop_event = threading.Event()

    def stop(self) -> None:
        """Solicita la detención limpia del proceso ping activo."""
        self._stop_event.set()

    def run(self) -> None:
        try:
            code = net_tasks.stream_ping(
                self._target,
                count=self._count,
                continuous=self._continuous,
                line_cb=self.line_received.emit,
                stop_event=self._stop_event,
                log=self.log_message.emit,
            )
            self.finished_code.emit(code)
        except Exception as exc:
            msg = f"Error al ejecutar ping hacia {self._target}: {net_tasks.format_task_exception(exc)}"
            self.log_message.emit(f"[ERROR] {msg}")
            self.failed.emit(msg)
