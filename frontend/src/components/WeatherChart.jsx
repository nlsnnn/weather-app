import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
} from "recharts";
import { formatTime, formatDate, formatTemperature } from "../utils/formatters";

const CustomTooltip = ({ active, payload }) => {
  if (active && payload && payload.length) {
    const data = payload[0].payload;
    return (
      <div className="bg-white px-4 py-3 rounded-lg shadow-lg border border-gray-100">
        <p className="text-sm text-gray-600 mb-1">
          {formatDate(data.timestamp)}
        </p>
        <p className="text-lg font-semibold text-gray-900">
          {formatTemperature(data.temperature)}
        </p>
        {data.description && (
          <p className="text-xs text-gray-500 mt-1 capitalize">
            {data.description}
          </p>
        )}
      </div>
    );
  }
  return null;
};

const WeatherChart = ({ data, title }) => {
  if (!data || data.length === 0) {
    return (
      <div className="bg-white rounded-2xl shadow-sm p-8 mb-6">
        <h3 className="text-xl font-semibold text-gray-800 mb-4">{title}</h3>
        <div className="text-center py-12 text-gray-400">Нет данных</div>
      </div>
    );
  }

  const chartData = [...data].reverse();

  return (
    <div className="bg-white rounded-2xl shadow-sm p-8 mb-6">
      <h3 className="text-xl font-semibold text-gray-800 mb-6">{title}</h3>

      <ResponsiveContainer width="100%" height={300}>
        <LineChart
          data={chartData}
          margin={{ top: 5, right: 30, left: 0, bottom: 5 }}
        >
          <CartesianGrid strokeDasharray="3 3" stroke="#f0f0f0" />
          <XAxis
            dataKey="timestamp"
            tickFormatter={formatTime}
            stroke="#9ca3af"
            style={{ fontSize: "12px" }}
            tickMargin={8}
          />
          <YAxis
            stroke="#9ca3af"
            style={{ fontSize: "12px" }}
            tickFormatter={(value) => `${value}°C`}
            domain={["dataMin - 2", "dataMax + 2"]}
          />
          <Tooltip content={<CustomTooltip />} />
          <Line
            type="monotone"
            dataKey="temperature"
            stroke="#3b82f6"
            strokeWidth={2}
            dot={{ fill: "#3b82f6", r: 4 }}
            activeDot={{ r: 6 }}
          />
        </LineChart>
      </ResponsiveContainer>

      <div className="mt-4 text-sm text-gray-500 text-center">
        {data.length} записей / Температура во времени
      </div>
    </div>
  );
};

export default WeatherChart;
