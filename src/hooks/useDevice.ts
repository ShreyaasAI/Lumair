"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import type { SensorReading } from "@/lib/types";

export type DeviceStatus =
  | "idle"
  | "connecting"
  | "connected"
  | "disconnected"
  | "error";

interface UseDeviceOptions {
  host?: string;        // e.g. "lumair.local" or "192.168.1.42"
  wsPort?: number;      // default 81
  httpPort?: number;    // default 80
  autoConnect?: boolean;
}

interface UseDeviceReturn {
  status: DeviceStatus;
  reading: SensorReading | null;
  history: SensorReading[];
  error: string | null;
  rssi: number | null;
  host: string;
  setHost: (h: string) => void;
  connect: () => void;
  disconnect: () => void;
}

const HISTORY_MAX = 120;

function defaultHost(): string {
  if (typeof window !== "undefined") {
    const fromEnv = process.env.NEXT_PUBLIC_DEVICE_HOST;
    if (fromEnv) return fromEnv;
  }
  return "lumair.local";
}

export function useDevice(opts: UseDeviceOptions = {}): UseDeviceReturn {
  const {
    wsPort = 81,
    autoConnect = true,
  } = opts;

  const [host, setHostState] = useState<string>(opts.host ?? defaultHost());
  const [status, setStatus] = useState<DeviceStatus>("idle");
  const [reading, setReading] = useState<SensorReading | null>(null);
  const [history, setHistory] = useState<SensorReading[]>([]);
  const [error, setError] = useState<string | null>(null);
  const [rssi, setRssi] = useState<number | null>(null);

  const wsRef = useRef<WebSocket | null>(null);
  const reconnectTimer = useRef<ReturnType<typeof setTimeout> | null>(null);
  const manualDisconnect = useRef(false);

  const pushReading = useCallback((r: SensorReading & { rssi?: number }) => {
    if (typeof r.rssi === "number") setRssi(r.rssi);
    setReading(r);
    setHistory((prev) => {
      const next = [...prev, r];
      if (next.length > HISTORY_MAX) next.shift();
      return next;
    });
  }, []);

  const closeSocket = useCallback(() => {
    if (reconnectTimer.current) {
      clearTimeout(reconnectTimer.current);
      reconnectTimer.current = null;
    }
    try { wsRef.current?.close(); } catch {}
    wsRef.current = null;
  }, []);

  const connect = useCallback(() => {
    manualDisconnect.current = false;
    closeSocket();
    setError(null);
    setStatus("connecting");

    const url = `ws://${host}:${wsPort}/`;
    let socket: WebSocket;
    try {
      socket = new WebSocket(url);
    } catch (e) {
      setError(e instanceof Error ? e.message : "websocket init failed");
      setStatus("error");
      return;
    }
    wsRef.current = socket;

    socket.onopen = () => {
      setStatus("connected");
      setError(null);
    };

    socket.onmessage = (event) => {
      try {
        const data = JSON.parse(event.data);
        if (typeof data.pm25 === "number") {
          data._ts = Date.now();
          pushReading(data);
        }
      } catch {
        /* ignore non-JSON frames */
      }
    };

    socket.onerror = () => {
      setError(`Cannot reach ${host}:${wsPort}`);
      setStatus("error");
    };

    socket.onclose = () => {
      wsRef.current = null;
      if (manualDisconnect.current) {
        setStatus("disconnected");
        return;
      }
      // auto-retry after 3 s
      setStatus("connecting");
      reconnectTimer.current = setTimeout(() => connect(), 3000);
    };
  }, [host, wsPort, pushReading, closeSocket]);

  const disconnect = useCallback(() => {
    manualDisconnect.current = true;
    closeSocket();
    setStatus("disconnected");
  }, [closeSocket]);

  const setHost = useCallback((h: string) => {
    setHostState(h);
  }, []);

  // auto-connect on mount + whenever host changes
  useEffect(() => {
    if (!autoConnect) return;
    connect();
    return () => closeSocket();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [host, autoConnect]);

  return {
    status,
    reading,
    history,
    error,
    rssi,
    host,
    setHost,
    connect,
    disconnect,
  };
}
