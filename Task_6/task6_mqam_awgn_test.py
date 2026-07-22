#!/usr/bin/env python3
# -*- coding: utf-8 -*-

#
# SPDX-License-Identifier: GPL-3.0
#
# GNU Radio Python Flow Graph
# Title: Task 6 - M-QAM con canal AWGN
# Author: aldop
# GNU Radio version: 3.10.12.0

from PyQt5 import Qt
from gnuradio import qtgui
from PyQt5 import QtCore
from PyQt5.QtCore import QObject, pyqtSlot
from gnuradio import analog
from gnuradio import blocks
import pmt
from gnuradio import filter
from gnuradio.filter import firdes
from gnuradio import gr
from gnuradio.fft import window
import sys
import signal
from PyQt5 import Qt
from argparse import ArgumentParser
from gnuradio.eng_arg import eng_float, intx
from gnuradio import eng_notation
import math
import sip
import task6_mqam_awgn_test_epy_block_0 as epy_block_0  # embedded python block
import task6_mqam_awgn_test_epy_block_1 as epy_block_1  # embedded python block
import task6_mqam_awgn_test_epy_block_2 as epy_block_2  # embedded python block
import task6_mqam_awgn_test_epy_block_3 as epy_block_3  # embedded python block
import task6_mqam_awgn_test_epy_block_4 as epy_block_4  # embedded python block
import task6_mqam_awgn_test_epy_block_5 as epy_block_5  # embedded python block
import threading



class task6_mqam_awgn_test(gr.top_block, Qt.QWidget):

    def __init__(self):
        gr.top_block.__init__(self, "Task 6 - M-QAM con canal AWGN", catch_exceptions=True)
        Qt.QWidget.__init__(self)
        self.setWindowTitle("Task 6 - M-QAM con canal AWGN")
        qtgui.util.check_set_qss()
        try:
            self.setWindowIcon(Qt.QIcon.fromTheme('gnuradio-grc'))
        except BaseException as exc:
            print(f"Qt GUI: Could not set Icon: {str(exc)}", file=sys.stderr)
        self.top_scroll_layout = Qt.QVBoxLayout()
        self.setLayout(self.top_scroll_layout)
        self.top_scroll = Qt.QScrollArea()
        self.top_scroll.setFrameStyle(Qt.QFrame.NoFrame)
        self.top_scroll_layout.addWidget(self.top_scroll)
        self.top_scroll.setWidgetResizable(True)
        self.top_widget = Qt.QWidget()
        self.top_scroll.setWidget(self.top_widget)
        self.top_layout = Qt.QVBoxLayout(self.top_widget)
        self.top_grid_layout = Qt.QGridLayout()
        self.top_layout.addLayout(self.top_grid_layout)

        self.settings = Qt.QSettings("gnuradio/flowgraphs", "task6_mqam_awgn_test")

        try:
            geometry = self.settings.value("geometry")
            if geometry:
                self.restoreGeometry(geometry)
        except BaseException as exc:
            print(f"Qt GUI: Could not restore geometry: {str(exc)}", file=sys.stderr)
        self.flowgraph_started = threading.Event()

        ##################################################
        # Variables
        ##################################################
        self.file_len = file_len = 420
        self.M = M = 16
        self.payload_len = payload_len = file_len
        self.header_len = header_len = 4
        self.bits_per_symbol = bits_per_symbol = int(math.log2(M))
        self.symbol_rate = symbol_rate = 500
        self.sps = sps = 8
        self.k_Q = k_Q = bits_per_symbol // 2
        self.k_I = k_I = (bits_per_symbol + 1) // 2
        self.frame_bytes = frame_bytes = header_len + payload_len
        self.span_symbols = span_symbols = 11
        self.samp_rate = samp_rate = symbol_rate * sps
        self.rolloff = rolloff = 0.35
        self.preamble_len = preamble_len = 64
        self.data_frame_symbols = data_frame_symbols = (
            frame_bytes * 8
            + bits_per_symbol
            - 1
        ) // bits_per_symbol
        self.M_Q = M_Q = 1 << k_Q
        self.M_I = M_I = 1 << k_I
        self.valid_bits = valid_bits = file_len * 8
        self.total_tx_symbols = total_tx_symbols = (
            preamble_len
            + data_frame_symbols
        )
        self.tail_bytes = tail_bytes = 16
        self.sample_phase = sample_phase = 1
        self.rrc_taps_tx = rrc_taps_tx = firdes.root_raised_cosine(
            sps,
            samp_rate,
            symbol_rate,
            rolloff,
            span_symbols * sps + 1
        )
        self.rrc_taps_rx = rrc_taps_rx = firdes.root_raised_cosine(
            1.0,
            samp_rate,
            symbol_rate,
            rolloff,
            span_symbols * sps + 1
        )
        self.results_csv = results_csv = r"C:\Users\aldop\OneDrive\Documentos\UCA\2026\Teleco 1\TPF\task6_m_qam_2\ser_ber_results.csv"
        self.qam_norm = qam_norm = math.sqrt((M_I**2 + M_Q**2 - 2) / 3.0)
        self.preamble_seed = preamble_seed = 44257
        self.num_symbols = num_symbols = (file_len * 8 + bits_per_symbol - 1) // bits_per_symbol
        self.num_output_bytes = num_output_bytes = file_len
        self.noise_amp = noise_amp = 0.00
        self.frame_symbols = frame_symbols = preamble_len + (
            (frame_bytes * 8 + bits_per_symbol - 1)
            // bits_per_symbol
        )
        self.corr_threshold = corr_threshold = 0.80
        self.channel_gain = channel_gain = 1.0

        ##################################################
        # Blocks
        ##################################################

        self._sample_phase_range = qtgui.Range(0, 7, 1, 1, 200)
        self._sample_phase_win = qtgui.RangeWidget(self._sample_phase_range, self.set_sample_phase, "Fase de muestreo", "counter_slider", int, QtCore.Qt.Horizontal)
        self.top_layout.addWidget(self._sample_phase_win)
        self._noise_amp_range = qtgui.Range(0, 0.5, 0.01, 0.00, 200)
        self._noise_amp_win = qtgui.RangeWidget(self._noise_amp_range, self.set_noise_amp, "Amplitud AWGN", "counter_slider", float, QtCore.Qt.Horizontal)
        self.top_layout.addWidget(self._noise_amp_win)
        # Create the options list
        self._M_options = [8, 16, 32, 64, 128, 256]
        # Create the labels list
        self._M_labels = ['8-QAM', '16-QAM', '32-QAM', '64-QAM', '128-QAM', '256-QAM']
        # Create the combo box
        self._M_tool_bar = Qt.QToolBar(self)
        self._M_tool_bar.addWidget(Qt.QLabel("Orden M-QAM" + ": "))
        self._M_combo_box = Qt.QComboBox()
        self._M_tool_bar.addWidget(self._M_combo_box)
        for _label in self._M_labels: self._M_combo_box.addItem(_label)
        self._M_callback = lambda i: Qt.QMetaObject.invokeMethod(self._M_combo_box, "setCurrentIndex", Qt.Q_ARG("int", self._M_options.index(i)))
        self._M_callback(self.M)
        self._M_combo_box.currentIndexChanged.connect(
            lambda i: self.set_M(self._M_options[i]))
        # Create the radio buttons
        self.top_layout.addWidget(self._M_tool_bar)
        self.qtgui_time_sink_x_1 = qtgui.time_sink_c(
            1024, #size
            samp_rate, #samp_rate
            "Señal temporal RX después del filtro adaptado", #name
            1, #number of inputs
            None # parent
        )
        self.qtgui_time_sink_x_1.set_update_time(0.10)
        self.qtgui_time_sink_x_1.set_y_axis(-2, 2)

        self.qtgui_time_sink_x_1.set_y_label('Amplitude', "")

        self.qtgui_time_sink_x_1.enable_tags(True)
        self.qtgui_time_sink_x_1.set_trigger_mode(qtgui.TRIG_MODE_FREE, qtgui.TRIG_SLOPE_POS, 0.0, 0, 0, "")
        self.qtgui_time_sink_x_1.enable_autoscale(False)
        self.qtgui_time_sink_x_1.enable_grid(True)
        self.qtgui_time_sink_x_1.enable_axis_labels(True)
        self.qtgui_time_sink_x_1.enable_control_panel(False)
        self.qtgui_time_sink_x_1.enable_stem_plot(False)


        labels = ['RX - Componente I', 'RX - Componente Q', 'Signal 3', 'Signal 4', 'Signal 5',
            'Signal 6', 'Signal 7', 'Signal 8', 'Signal 9', 'Signal 10']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ['blue', 'red', 'green', 'black', 'cyan',
            'magenta', 'yellow', 'dark red', 'dark green', 'dark blue']
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]
        styles = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        markers = [-1, -1, -1, -1, -1,
            -1, -1, -1, -1, -1]


        for i in range(2):
            if len(labels[i]) == 0:
                if (i % 2 == 0):
                    self.qtgui_time_sink_x_1.set_line_label(i, "Re{{Data {0}}}".format(i/2))
                else:
                    self.qtgui_time_sink_x_1.set_line_label(i, "Im{{Data {0}}}".format(i/2))
            else:
                self.qtgui_time_sink_x_1.set_line_label(i, labels[i])
            self.qtgui_time_sink_x_1.set_line_width(i, widths[i])
            self.qtgui_time_sink_x_1.set_line_color(i, colors[i])
            self.qtgui_time_sink_x_1.set_line_style(i, styles[i])
            self.qtgui_time_sink_x_1.set_line_marker(i, markers[i])
            self.qtgui_time_sink_x_1.set_line_alpha(i, alphas[i])

        self._qtgui_time_sink_x_1_win = sip.wrapinstance(self.qtgui_time_sink_x_1.qwidget(), Qt.QWidget)
        self.top_grid_layout.addWidget(self._qtgui_time_sink_x_1_win, 1, 1, 1, 1)
        for r in range(1, 2):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(1, 2):
            self.top_grid_layout.setColumnStretch(c, 1)
        self.qtgui_time_sink_x_0 = qtgui.time_sink_c(
            1024, #size
            samp_rate, #samp_rate
            "Señal temporal TX en banda base", #name
            1, #number of inputs
            None # parent
        )
        self.qtgui_time_sink_x_0.set_update_time(0.10)
        self.qtgui_time_sink_x_0.set_y_axis(-2, 2)

        self.qtgui_time_sink_x_0.set_y_label('Amplitude', "")

        self.qtgui_time_sink_x_0.enable_tags(True)
        self.qtgui_time_sink_x_0.set_trigger_mode(qtgui.TRIG_MODE_FREE, qtgui.TRIG_SLOPE_POS, 0.0, 0, 0, "")
        self.qtgui_time_sink_x_0.enable_autoscale(False)
        self.qtgui_time_sink_x_0.enable_grid(True)
        self.qtgui_time_sink_x_0.enable_axis_labels(True)
        self.qtgui_time_sink_x_0.enable_control_panel(False)
        self.qtgui_time_sink_x_0.enable_stem_plot(False)


        labels = ['TX - Componente I', 'TX - Componente Q', 'Signal 3', 'Signal 4', 'Signal 5',
            'Signal 6', 'Signal 7', 'Signal 8', 'Signal 9', 'Signal 10']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ['blue', 'red', 'green', 'black', 'cyan',
            'magenta', 'yellow', 'dark red', 'dark green', 'dark blue']
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]
        styles = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        markers = [-1, -1, -1, -1, -1,
            -1, -1, -1, -1, -1]


        for i in range(2):
            if len(labels[i]) == 0:
                if (i % 2 == 0):
                    self.qtgui_time_sink_x_0.set_line_label(i, "Re{{Data {0}}}".format(i/2))
                else:
                    self.qtgui_time_sink_x_0.set_line_label(i, "Im{{Data {0}}}".format(i/2))
            else:
                self.qtgui_time_sink_x_0.set_line_label(i, labels[i])
            self.qtgui_time_sink_x_0.set_line_width(i, widths[i])
            self.qtgui_time_sink_x_0.set_line_color(i, colors[i])
            self.qtgui_time_sink_x_0.set_line_style(i, styles[i])
            self.qtgui_time_sink_x_0.set_line_marker(i, markers[i])
            self.qtgui_time_sink_x_0.set_line_alpha(i, alphas[i])

        self._qtgui_time_sink_x_0_win = sip.wrapinstance(self.qtgui_time_sink_x_0.qwidget(), Qt.QWidget)
        self.top_grid_layout.addWidget(self._qtgui_time_sink_x_0_win, 1, 0, 1, 1)
        for r in range(1, 2):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(0, 1):
            self.top_grid_layout.setColumnStretch(c, 1)
        self.qtgui_freq_sink_x_1 = qtgui.freq_sink_c(
            1024, #size
            window.WIN_BLACKMAN_hARRIS, #wintype
            0, #fc
            samp_rate, #bw
            "Espectro RX después del filtro adaptado", #name
            1,
            None # parent
        )
        self.qtgui_freq_sink_x_1.set_update_time(0.10)
        self.qtgui_freq_sink_x_1.set_y_axis((-120), 10)
        self.qtgui_freq_sink_x_1.set_y_label('Relative Gain', 'dB')
        self.qtgui_freq_sink_x_1.set_trigger_mode(qtgui.TRIG_MODE_FREE, 0.0, 0, "")
        self.qtgui_freq_sink_x_1.enable_autoscale(False)
        self.qtgui_freq_sink_x_1.enable_grid(True)
        self.qtgui_freq_sink_x_1.set_fft_average(0.2)
        self.qtgui_freq_sink_x_1.enable_axis_labels(True)
        self.qtgui_freq_sink_x_1.enable_control_panel(False)
        self.qtgui_freq_sink_x_1.set_fft_window_normalized(False)



        labels = ['', '', '', '', '',
            '', '', '', '', '']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ["blue", "red", "green", "black", "cyan",
            "magenta", "yellow", "dark red", "dark green", "dark blue"]
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]

        for i in range(1):
            if len(labels[i]) == 0:
                self.qtgui_freq_sink_x_1.set_line_label(i, "Data {0}".format(i))
            else:
                self.qtgui_freq_sink_x_1.set_line_label(i, labels[i])
            self.qtgui_freq_sink_x_1.set_line_width(i, widths[i])
            self.qtgui_freq_sink_x_1.set_line_color(i, colors[i])
            self.qtgui_freq_sink_x_1.set_line_alpha(i, alphas[i])

        self._qtgui_freq_sink_x_1_win = sip.wrapinstance(self.qtgui_freq_sink_x_1.qwidget(), Qt.QWidget)
        self.top_grid_layout.addWidget(self._qtgui_freq_sink_x_1_win, 2, 1, 1, 1)
        for r in range(2, 3):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(1, 2):
            self.top_grid_layout.setColumnStretch(c, 1)
        self.qtgui_freq_sink_x_0 = qtgui.freq_sink_c(
            1024, #size
            window.WIN_BLACKMAN_hARRIS, #wintype
            0, #fc
            samp_rate, #bw
            "Espectro TX M-QAM", #name
            1,
            None # parent
        )
        self.qtgui_freq_sink_x_0.set_update_time(0.10)
        self.qtgui_freq_sink_x_0.set_y_axis((-120), 10)
        self.qtgui_freq_sink_x_0.set_y_label('Relative Gain', 'dB')
        self.qtgui_freq_sink_x_0.set_trigger_mode(qtgui.TRIG_MODE_FREE, 0.0, 0, "")
        self.qtgui_freq_sink_x_0.enable_autoscale(False)
        self.qtgui_freq_sink_x_0.enable_grid(True)
        self.qtgui_freq_sink_x_0.set_fft_average(0.2)
        self.qtgui_freq_sink_x_0.enable_axis_labels(True)
        self.qtgui_freq_sink_x_0.enable_control_panel(False)
        self.qtgui_freq_sink_x_0.set_fft_window_normalized(False)



        labels = ['', '', '', '', '',
            '', '', '', '', '']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ["blue", "red", "green", "black", "cyan",
            "magenta", "yellow", "dark red", "dark green", "dark blue"]
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]

        for i in range(1):
            if len(labels[i]) == 0:
                self.qtgui_freq_sink_x_0.set_line_label(i, "Data {0}".format(i))
            else:
                self.qtgui_freq_sink_x_0.set_line_label(i, labels[i])
            self.qtgui_freq_sink_x_0.set_line_width(i, widths[i])
            self.qtgui_freq_sink_x_0.set_line_color(i, colors[i])
            self.qtgui_freq_sink_x_0.set_line_alpha(i, alphas[i])

        self._qtgui_freq_sink_x_0_win = sip.wrapinstance(self.qtgui_freq_sink_x_0.qwidget(), Qt.QWidget)
        self.top_grid_layout.addWidget(self._qtgui_freq_sink_x_0_win, 2, 0, 1, 1)
        for r in range(2, 3):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(0, 1):
            self.top_grid_layout.setColumnStretch(c, 1)
        self.qtgui_const_sink_x_0_0 = qtgui.const_sink_c(
            256, #size
            "Constelación TX de Símbolos", #name
            1, #number of inputs
            None # parent
        )
        self.qtgui_const_sink_x_0_0.set_update_time(0.10)
        self.qtgui_const_sink_x_0_0.set_y_axis((-2), 2)
        self.qtgui_const_sink_x_0_0.set_x_axis((-2), 2)
        self.qtgui_const_sink_x_0_0.set_trigger_mode(qtgui.TRIG_MODE_FREE, qtgui.TRIG_SLOPE_POS, 0.0, 0, "")
        self.qtgui_const_sink_x_0_0.enable_autoscale(False)
        self.qtgui_const_sink_x_0_0.enable_grid(True)
        self.qtgui_const_sink_x_0_0.enable_axis_labels(True)


        labels = ['', '', '', '', '',
            '', '', '', '', '']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ["blue", "red", "green", "black", "cyan",
            "magenta", "yellow", "dark red", "dark green", "dark blue"]
        styles = [0, 0, 0, 0, 0,
            0, 0, 0, 0, 0]
        markers = [0, 0, 0, 0, 0,
            0, 0, 0, 0, 0]
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]

        for i in range(1):
            if len(labels[i]) == 0:
                self.qtgui_const_sink_x_0_0.set_line_label(i, "Data {0}".format(i))
            else:
                self.qtgui_const_sink_x_0_0.set_line_label(i, labels[i])
            self.qtgui_const_sink_x_0_0.set_line_width(i, widths[i])
            self.qtgui_const_sink_x_0_0.set_line_color(i, colors[i])
            self.qtgui_const_sink_x_0_0.set_line_style(i, styles[i])
            self.qtgui_const_sink_x_0_0.set_line_marker(i, markers[i])
            self.qtgui_const_sink_x_0_0.set_line_alpha(i, alphas[i])

        self._qtgui_const_sink_x_0_0_win = sip.wrapinstance(self.qtgui_const_sink_x_0_0.qwidget(), Qt.QWidget)
        self.top_grid_layout.addWidget(self._qtgui_const_sink_x_0_0_win, 0, 0, 1, 1)
        for r in range(0, 1):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(0, 1):
            self.top_grid_layout.setColumnStretch(c, 1)
        self.qtgui_const_sink_x_0 = qtgui.const_sink_c(
            256, #size
            "Constelación RX Muestreada", #name
            1, #number of inputs
            None # parent
        )
        self.qtgui_const_sink_x_0.set_update_time(0.10)
        self.qtgui_const_sink_x_0.set_y_axis((-2), 2)
        self.qtgui_const_sink_x_0.set_x_axis((-2), 2)
        self.qtgui_const_sink_x_0.set_trigger_mode(qtgui.TRIG_MODE_FREE, qtgui.TRIG_SLOPE_POS, 0.0, 0, "")
        self.qtgui_const_sink_x_0.enable_autoscale(False)
        self.qtgui_const_sink_x_0.enable_grid(True)
        self.qtgui_const_sink_x_0.enable_axis_labels(True)


        labels = ['', '', '', '', '',
            '', '', '', '', '']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ["blue", "red", "green", "black", "cyan",
            "magenta", "yellow", "dark red", "dark green", "dark blue"]
        styles = [0, 0, 0, 0, 0,
            0, 0, 0, 0, 0]
        markers = [0, 0, 0, 0, 0,
            0, 0, 0, 0, 0]
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]

        for i in range(1):
            if len(labels[i]) == 0:
                self.qtgui_const_sink_x_0.set_line_label(i, "Data {0}".format(i))
            else:
                self.qtgui_const_sink_x_0.set_line_label(i, labels[i])
            self.qtgui_const_sink_x_0.set_line_width(i, widths[i])
            self.qtgui_const_sink_x_0.set_line_color(i, colors[i])
            self.qtgui_const_sink_x_0.set_line_style(i, styles[i])
            self.qtgui_const_sink_x_0.set_line_marker(i, markers[i])
            self.qtgui_const_sink_x_0.set_line_alpha(i, alphas[i])

        self._qtgui_const_sink_x_0_win = sip.wrapinstance(self.qtgui_const_sink_x_0.qwidget(), Qt.QWidget)
        self.top_grid_layout.addWidget(self._qtgui_const_sink_x_0_win, 0, 1, 1, 1)
        for r in range(0, 1):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(1, 2):
            self.top_grid_layout.setColumnStretch(c, 1)
        self.interp_fir_filter_xxx_0 = filter.interp_fir_filter_ccf(sps, rrc_taps_tx)
        self.interp_fir_filter_xxx_0.declare_sample_delay(0)
        self.fir_filter_xxx_0 = filter.fir_filter_ccf(1, rrc_taps_rx)
        self.fir_filter_xxx_0.declare_sample_delay(0)
        self.epy_block_5 = epy_block_5.blk(M=M, preamble_len=preamble_len, data_symbols=data_frame_symbols, seed=preamble_seed, threshold=corr_threshold, correct_phase=True, correct_gain=True, debug=True)
        self.epy_block_4 = epy_block_4.blk(M=M, preamble_len=preamble_len, seed=preamble_seed)
        self.epy_block_4.set_block_alias("M-QAM Symbol Preamble Inserter")
        self.epy_block_3 = epy_block_3.blk(M=M, payload_len=file_len, tail_bytes=tail_bytes)
        self.epy_block_3.set_block_alias("M-QAM Frame Generator")
        self.epy_block_2 = epy_block_2.blk(M=M, total_symbols=data_frame_symbols, valid_bits=frame_bytes * 8, noise_amp=noise_amp, csv_path=results_csv)
        self.epy_block_1 = epy_block_1.blk(M=M)
        self.epy_block_0 = epy_block_0.blk(M=M)
        self.blocks_throttle2_0 = blocks.throttle( gr.sizeof_gr_complex*1, samp_rate, True, 0 if "auto" == "auto" else max( int(float(0.1) * samp_rate) if "auto" == "time" else int(0.1), 1) )
        self.blocks_skiphead_0 = blocks.skiphead(gr.sizeof_gr_complex*1, ((span_symbols - 1) * sps + sample_phase))
        self.blocks_repack_bits_bb_1 = blocks.repack_bits_bb(bits_per_symbol, 8, "", False, gr.GR_LSB_FIRST)
        self.blocks_repack_bits_bb_0 = blocks.repack_bits_bb(8, bits_per_symbol, "", False, gr.GR_LSB_FIRST)
        self.blocks_multiply_const_vxx_0 = blocks.multiply_const_cc(channel_gain)
        self.blocks_keep_one_in_n_0 = blocks.keep_one_in_n(gr.sizeof_gr_complex*1, sps)
        self.blocks_head_7 = blocks.head(gr.sizeof_char*1, total_tx_symbols)
        self.blocks_head_6 = blocks.head(gr.sizeof_char*1, frame_bytes)
        self.blocks_head_5 = blocks.head(gr.sizeof_char*1, file_len)
        self.blocks_head_5.set_block_alias("head_payload_tx")
        self.blocks_head_4 = blocks.head(gr.sizeof_char*1, data_frame_symbols)
        self.blocks_head_4.set_block_alias("head_ser_rx")
        self.blocks_head_3 = blocks.head(gr.sizeof_char*1, data_frame_symbols)
        self.blocks_head_3.set_block_alias("head_ser_tx")
        self.blocks_head_2 = blocks.head(gr.sizeof_char*1, data_frame_symbols)
        self.blocks_head_1 = blocks.head(gr.sizeof_char*1, data_frame_symbols)
        self.blocks_head_0 = blocks.head(gr.sizeof_char*1, frame_bytes)
        self.blocks_file_source_0 = blocks.file_source(gr.sizeof_char*1, 'C:\\Users\\aldop\\OneDrive\\Documentos\\UCA\\2026\\Teleco 1\\TPF\\task6_m_qam_2\\task6_test_420.bin', False, 0, 0)
        self.blocks_file_source_0.set_begin_tag(pmt.PMT_NIL)
        self.blocks_file_sink_3 = blocks.file_sink(gr.sizeof_char*1, 'C:\\Users\\aldop\\OneDrive\\Documentos\\UCA\\2026\\Teleco 1\\TPF\\task6_m_qam_2\\tx_frame_with_preamble.bin', False)
        self.blocks_file_sink_3.set_unbuffered(False)
        self.blocks_file_sink_2 = blocks.file_sink(gr.sizeof_char*1, 'C:\\Users\\aldop\\OneDrive\\Documentos\\UCA\\2026\\Teleco 1\\TPF\\task6_m_qam_2\\framed_bytes_test.bin', False)
        self.blocks_file_sink_2.set_unbuffered(False)
        self.blocks_file_sink_1 = blocks.file_sink(gr.sizeof_char*1, 'C:\\Users\\aldop\\OneDrive\\Documentos\\UCA\\2026\\Teleco 1\\TPF\\task6_m_qam_2\\framed_bytes_rx.bin', False)
        self.blocks_file_sink_1.set_unbuffered(True)
        self.blocks_file_sink_0_0 = blocks.file_sink(gr.sizeof_char*1, 'C:\\Users\\aldop\\OneDrive\\Documentos\\UCA\\2026\\Teleco 1\\TPF\\task6_m_qam_2\\tx_symbols.bin', False)
        self.blocks_file_sink_0_0.set_unbuffered(False)
        self.blocks_file_sink_0 = blocks.file_sink(gr.sizeof_char*1, 'C:\\Users\\aldop\\OneDrive\\Documentos\\UCA\\2026\\Teleco 1\\TPF\\task6_m_qam_2\\rx_symbols.bin', False)
        self.blocks_file_sink_0.set_unbuffered(False)
        self.blocks_add_xx_0 = blocks.add_vcc(1)
        self.analog_noise_source_x_0 = analog.noise_source_c(analog.GR_GAUSSIAN, noise_amp, 0)


        ##################################################
        # Connections
        ##################################################
        self.connect((self.analog_noise_source_x_0, 0), (self.blocks_add_xx_0, 1))
        self.connect((self.blocks_add_xx_0, 0), (self.blocks_throttle2_0, 0))
        self.connect((self.blocks_file_source_0, 0), (self.blocks_head_5, 0))
        self.connect((self.blocks_head_0, 0), (self.blocks_file_sink_1, 0))
        self.connect((self.blocks_head_1, 0), (self.blocks_file_sink_0_0, 0))
        self.connect((self.blocks_head_2, 0), (self.blocks_file_sink_0, 0))
        self.connect((self.blocks_head_3, 0), (self.epy_block_2, 0))
        self.connect((self.blocks_head_4, 0), (self.epy_block_2, 1))
        self.connect((self.blocks_head_5, 0), (self.epy_block_3, 0))
        self.connect((self.blocks_head_6, 0), (self.blocks_file_sink_2, 0))
        self.connect((self.blocks_head_7, 0), (self.blocks_file_sink_3, 0))
        self.connect((self.blocks_keep_one_in_n_0, 0), (self.epy_block_5, 0))
        self.connect((self.blocks_keep_one_in_n_0, 0), (self.qtgui_const_sink_x_0, 0))
        self.connect((self.blocks_multiply_const_vxx_0, 0), (self.blocks_add_xx_0, 0))
        self.connect((self.blocks_repack_bits_bb_0, 0), (self.blocks_head_1, 0))
        self.connect((self.blocks_repack_bits_bb_0, 0), (self.blocks_head_3, 0))
        self.connect((self.blocks_repack_bits_bb_0, 0), (self.epy_block_4, 0))
        self.connect((self.blocks_repack_bits_bb_1, 0), (self.blocks_head_0, 0))
        self.connect((self.blocks_skiphead_0, 0), (self.blocks_keep_one_in_n_0, 0))
        self.connect((self.blocks_throttle2_0, 0), (self.fir_filter_xxx_0, 0))
        self.connect((self.epy_block_0, 0), (self.interp_fir_filter_xxx_0, 0))
        self.connect((self.epy_block_0, 0), (self.qtgui_const_sink_x_0_0, 0))
        self.connect((self.epy_block_1, 0), (self.blocks_head_2, 0))
        self.connect((self.epy_block_1, 0), (self.blocks_head_4, 0))
        self.connect((self.epy_block_1, 0), (self.blocks_repack_bits_bb_1, 0))
        self.connect((self.epy_block_3, 0), (self.blocks_head_6, 0))
        self.connect((self.epy_block_3, 0), (self.blocks_repack_bits_bb_0, 0))
        self.connect((self.epy_block_4, 0), (self.blocks_head_7, 0))
        self.connect((self.epy_block_4, 0), (self.epy_block_0, 0))
        self.connect((self.epy_block_5, 0), (self.epy_block_1, 0))
        self.connect((self.fir_filter_xxx_0, 0), (self.blocks_skiphead_0, 0))
        self.connect((self.fir_filter_xxx_0, 0), (self.qtgui_freq_sink_x_1, 0))
        self.connect((self.fir_filter_xxx_0, 0), (self.qtgui_time_sink_x_1, 0))
        self.connect((self.interp_fir_filter_xxx_0, 0), (self.blocks_multiply_const_vxx_0, 0))
        self.connect((self.interp_fir_filter_xxx_0, 0), (self.qtgui_freq_sink_x_0, 0))
        self.connect((self.interp_fir_filter_xxx_0, 0), (self.qtgui_time_sink_x_0, 0))


    def closeEvent(self, event):
        self.settings = Qt.QSettings("gnuradio/flowgraphs", "task6_mqam_awgn_test")
        self.settings.setValue("geometry", self.saveGeometry())
        self.stop()
        self.wait()

        event.accept()

    def get_file_len(self):
        return self.file_len

    def set_file_len(self, file_len):
        self.file_len = file_len
        self.set_num_output_bytes(self.file_len)
        self.set_num_symbols((self.file_len * 8 + self.bits_per_symbol - 1) // self.bits_per_symbol)
        self.set_payload_len(self.file_len)
        self.set_valid_bits(self.file_len * 8)
        self.blocks_head_5.set_length(self.file_len)
        self.epy_block_3.payload_len = self.file_len

    def get_M(self):
        return self.M

    def set_M(self, M):
        self.M = M
        self._M_callback(self.M)
        self.set_bits_per_symbol(int(math.log2(self.M)))
        self.epy_block_0.M = self.M
        self.epy_block_1.M = self.M
        self.epy_block_2.M = self.M
        self.epy_block_3.M = self.M
        self.epy_block_4.M = self.M
        self.epy_block_5.M = self.M

    def get_payload_len(self):
        return self.payload_len

    def set_payload_len(self, payload_len):
        self.payload_len = payload_len
        self.set_frame_bytes(self.header_len + self.payload_len)

    def get_header_len(self):
        return self.header_len

    def set_header_len(self, header_len):
        self.header_len = header_len
        self.set_frame_bytes(self.header_len + self.payload_len)

    def get_bits_per_symbol(self):
        return self.bits_per_symbol

    def set_bits_per_symbol(self, bits_per_symbol):
        self.bits_per_symbol = bits_per_symbol
        self.set_data_frame_symbols((
            self.frame_bytes * 8
            + self.bits_per_symbol
            - 1
        ) // self.bits_per_symbol)
        self.set_frame_symbols(self.preamble_len + (
            (self.frame_bytes * 8 + self.bits_per_symbol - 1)
            // self.bits_per_symbol
        ))
        self.set_k_I((self.bits_per_symbol + 1) // 2)
        self.set_k_Q(self.bits_per_symbol // 2)
        self.set_num_symbols((self.file_len * 8 + self.bits_per_symbol - 1) // self.bits_per_symbol)
        self.blocks_repack_bits_bb_0.set_k_and_l(8,self.bits_per_symbol)
        self.blocks_repack_bits_bb_1.set_k_and_l(self.bits_per_symbol,8)

    def get_symbol_rate(self):
        return self.symbol_rate

    def set_symbol_rate(self, symbol_rate):
        self.symbol_rate = symbol_rate
        self.set_rrc_taps_rx(firdes.root_raised_cosine(
            1.0,
            self.samp_rate,
            self.symbol_rate,
            self.rolloff,
            self.span_symbols * self.sps + 1
        ))
        self.set_rrc_taps_tx(firdes.root_raised_cosine(
            self.sps,
            self.samp_rate,
            self.symbol_rate,
            self.rolloff,
            self.span_symbols * self.sps + 1
        ))
        self.set_samp_rate(self.symbol_rate * self.sps)

    def get_sps(self):
        return self.sps

    def set_sps(self, sps):
        self.sps = sps
        self.set_rrc_taps_rx(firdes.root_raised_cosine(
            1.0,
            self.samp_rate,
            self.symbol_rate,
            self.rolloff,
            self.span_symbols * self.sps + 1
        ))
        self.set_rrc_taps_tx(firdes.root_raised_cosine(
            self.sps,
            self.samp_rate,
            self.symbol_rate,
            self.rolloff,
            self.span_symbols * self.sps + 1
        ))
        self.set_samp_rate(self.symbol_rate * self.sps)
        self.blocks_keep_one_in_n_0.set_n(self.sps)

    def get_k_Q(self):
        return self.k_Q

    def set_k_Q(self, k_Q):
        self.k_Q = k_Q
        self.set_M_Q(1 << self.k_Q)

    def get_k_I(self):
        return self.k_I

    def set_k_I(self, k_I):
        self.k_I = k_I
        self.set_M_I(1 << self.k_I)

    def get_frame_bytes(self):
        return self.frame_bytes

    def set_frame_bytes(self, frame_bytes):
        self.frame_bytes = frame_bytes
        self.set_data_frame_symbols((
            self.frame_bytes * 8
            + self.bits_per_symbol
            - 1
        ) // self.bits_per_symbol)
        self.set_frame_symbols(self.preamble_len + (
            (self.frame_bytes * 8 + self.bits_per_symbol - 1)
            // self.bits_per_symbol
        ))
        self.blocks_head_0.set_length(self.frame_bytes)
        self.blocks_head_6.set_length(self.frame_bytes)
        self.epy_block_2.valid_bits = self.frame_bytes * 8

    def get_span_symbols(self):
        return self.span_symbols

    def set_span_symbols(self, span_symbols):
        self.span_symbols = span_symbols
        self.set_rrc_taps_rx(firdes.root_raised_cosine(
            1.0,
            self.samp_rate,
            self.symbol_rate,
            self.rolloff,
            self.span_symbols * self.sps + 1
        ))
        self.set_rrc_taps_tx(firdes.root_raised_cosine(
            self.sps,
            self.samp_rate,
            self.symbol_rate,
            self.rolloff,
            self.span_symbols * self.sps + 1
        ))

    def get_samp_rate(self):
        return self.samp_rate

    def set_samp_rate(self, samp_rate):
        self.samp_rate = samp_rate
        self.set_rrc_taps_rx(firdes.root_raised_cosine(
            1.0,
            self.samp_rate,
            self.symbol_rate,
            self.rolloff,
            self.span_symbols * self.sps + 1
        ))
        self.set_rrc_taps_tx(firdes.root_raised_cosine(
            self.sps,
            self.samp_rate,
            self.symbol_rate,
            self.rolloff,
            self.span_symbols * self.sps + 1
        ))
        self.blocks_throttle2_0.set_sample_rate(self.samp_rate)
        self.qtgui_freq_sink_x_0.set_frequency_range(0, self.samp_rate)
        self.qtgui_freq_sink_x_1.set_frequency_range(0, self.samp_rate)
        self.qtgui_time_sink_x_0.set_samp_rate(self.samp_rate)
        self.qtgui_time_sink_x_1.set_samp_rate(self.samp_rate)

    def get_rolloff(self):
        return self.rolloff

    def set_rolloff(self, rolloff):
        self.rolloff = rolloff
        self.set_rrc_taps_rx(firdes.root_raised_cosine(
            1.0,
            self.samp_rate,
            self.symbol_rate,
            self.rolloff,
            self.span_symbols * self.sps + 1
        ))
        self.set_rrc_taps_tx(firdes.root_raised_cosine(
            self.sps,
            self.samp_rate,
            self.symbol_rate,
            self.rolloff,
            self.span_symbols * self.sps + 1
        ))

    def get_preamble_len(self):
        return self.preamble_len

    def set_preamble_len(self, preamble_len):
        self.preamble_len = preamble_len
        self.set_frame_symbols(self.preamble_len + (
            (self.frame_bytes * 8 + self.bits_per_symbol - 1)
            // self.bits_per_symbol
        ))
        self.set_total_tx_symbols((
            self.preamble_len
            + self.data_frame_symbols
        ))
        self.epy_block_4.preamble_len = self.preamble_len
        self.epy_block_5.preamble_len = self.preamble_len

    def get_data_frame_symbols(self):
        return self.data_frame_symbols

    def set_data_frame_symbols(self, data_frame_symbols):
        self.data_frame_symbols = data_frame_symbols
        self.set_total_tx_symbols((
            self.preamble_len
            + self.data_frame_symbols
        ))
        self.blocks_head_1.set_length(self.data_frame_symbols)
        self.blocks_head_2.set_length(self.data_frame_symbols)
        self.blocks_head_3.set_length(self.data_frame_symbols)
        self.blocks_head_4.set_length(self.data_frame_symbols)
        self.epy_block_2.total_symbols = self.data_frame_symbols
        self.epy_block_5.data_symbols = self.data_frame_symbols

    def get_M_Q(self):
        return self.M_Q

    def set_M_Q(self, M_Q):
        self.M_Q = M_Q
        self.set_qam_norm(math.sqrt((self.M_I**2 + self.M_Q**2 - 2) / 3.0))

    def get_M_I(self):
        return self.M_I

    def set_M_I(self, M_I):
        self.M_I = M_I
        self.set_qam_norm(math.sqrt((self.M_I**2 + self.M_Q**2 - 2) / 3.0))

    def get_valid_bits(self):
        return self.valid_bits

    def set_valid_bits(self, valid_bits):
        self.valid_bits = valid_bits

    def get_total_tx_symbols(self):
        return self.total_tx_symbols

    def set_total_tx_symbols(self, total_tx_symbols):
        self.total_tx_symbols = total_tx_symbols
        self.blocks_head_7.set_length(self.total_tx_symbols)

    def get_tail_bytes(self):
        return self.tail_bytes

    def set_tail_bytes(self, tail_bytes):
        self.tail_bytes = tail_bytes
        self.epy_block_3.tail_bytes = self.tail_bytes

    def get_sample_phase(self):
        return self.sample_phase

    def set_sample_phase(self, sample_phase):
        self.sample_phase = sample_phase

    def get_rrc_taps_tx(self):
        return self.rrc_taps_tx

    def set_rrc_taps_tx(self, rrc_taps_tx):
        self.rrc_taps_tx = rrc_taps_tx
        self.interp_fir_filter_xxx_0.set_taps(self.rrc_taps_tx)

    def get_rrc_taps_rx(self):
        return self.rrc_taps_rx

    def set_rrc_taps_rx(self, rrc_taps_rx):
        self.rrc_taps_rx = rrc_taps_rx
        self.fir_filter_xxx_0.set_taps(self.rrc_taps_rx)

    def get_results_csv(self):
        return self.results_csv

    def set_results_csv(self, results_csv):
        self.results_csv = results_csv
        self.epy_block_2.csv_path = self.results_csv

    def get_qam_norm(self):
        return self.qam_norm

    def set_qam_norm(self, qam_norm):
        self.qam_norm = qam_norm

    def get_preamble_seed(self):
        return self.preamble_seed

    def set_preamble_seed(self, preamble_seed):
        self.preamble_seed = preamble_seed
        self.epy_block_4.seed = self.preamble_seed
        self.epy_block_5.seed = self.preamble_seed

    def get_num_symbols(self):
        return self.num_symbols

    def set_num_symbols(self, num_symbols):
        self.num_symbols = num_symbols

    def get_num_output_bytes(self):
        return self.num_output_bytes

    def set_num_output_bytes(self, num_output_bytes):
        self.num_output_bytes = num_output_bytes

    def get_noise_amp(self):
        return self.noise_amp

    def set_noise_amp(self, noise_amp):
        self.noise_amp = noise_amp
        self.analog_noise_source_x_0.set_amplitude(self.noise_amp)
        self.epy_block_2.noise_amp = self.noise_amp

    def get_frame_symbols(self):
        return self.frame_symbols

    def set_frame_symbols(self, frame_symbols):
        self.frame_symbols = frame_symbols

    def get_corr_threshold(self):
        return self.corr_threshold

    def set_corr_threshold(self, corr_threshold):
        self.corr_threshold = corr_threshold
        self.epy_block_5.threshold = self.corr_threshold

    def get_channel_gain(self):
        return self.channel_gain

    def set_channel_gain(self, channel_gain):
        self.channel_gain = channel_gain
        self.blocks_multiply_const_vxx_0.set_k(self.channel_gain)




def main(top_block_cls=task6_mqam_awgn_test, options=None):

    qapp = Qt.QApplication(sys.argv)

    tb = top_block_cls()

    tb.start()
    tb.flowgraph_started.set()

    tb.show()

    def sig_handler(sig=None, frame=None):
        tb.stop()
        tb.wait()

        Qt.QApplication.quit()

    signal.signal(signal.SIGINT, sig_handler)
    signal.signal(signal.SIGTERM, sig_handler)

    timer = Qt.QTimer()
    timer.start(500)
    timer.timeout.connect(lambda: None)

    qapp.exec_()

if __name__ == '__main__':
    main()
