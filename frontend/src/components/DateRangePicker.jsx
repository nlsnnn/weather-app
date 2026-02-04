import { useState } from "react";
import { formatDateTimeLocal } from "../utils/formatters";

const DateRangePicker = ({ onApply, onClear, loading }) => {
  const now = new Date();
  const oneWeekAgo = new Date(now.getTime() - 7 * 24 * 60 * 60 * 1000);

  const [dateFrom, setDateFrom] = useState(formatDateTimeLocal(oneWeekAgo));
  const [dateTo, setDateTo] = useState(formatDateTimeLocal(now));
  const [error, setError] = useState("");

  const handleApply = () => {
    setError("");

    if (!dateFrom || !dateTo) {
      setError("Выберите обе даты");
      return;
    }

    const from = new Date(dateFrom + ":00.000Z");
    const to = new Date(dateTo + ":00.000Z");

    if (from > to) {
      setError("Начальная дата должна быть раньше конечной");
      return;
    }

    if (from > new Date()) {
      setError("Начальная дата не может быть в будущем");
      return;
    }

    onApply(from, to);
  };

  const applyPreset = (hoursAgo) => {
    const now = new Date();
    const past = new Date(now.getTime() - hoursAgo * 60 * 60 * 1000);
    setDateFrom(formatDateTimeLocal(past));
    setDateTo(formatDateTimeLocal(now));
    setError("");
    onApply(past, now);
  };

  const handleClear = () => {
    const now = new Date();
    const oneWeekAgo = new Date(now.getTime() - 7 * 24 * 60 * 60 * 1000);
    setDateFrom(formatDateTimeLocal(oneWeekAgo));
    setDateTo(formatDateTimeLocal(now));
    setError("");
    onClear();
  };

  return (
    <div className="bg-white rounded-2xl shadow-sm p-6">
      <h2 className="text-2xl font-bold text-gray-900 mb-4">Фильтр по датам</h2>

      <div className="flex flex-col sm:flex-row gap-4 items-end">
        <div className="flex-1">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            С
          </label>
          <input
            type="datetime-local"
            value={dateFrom}
            onChange={(e) => setDateFrom(e.target.value)}
            className="w-full px-4 py-2.5 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none transition-all"
            disabled={loading}
          />
        </div>

        <div className="flex-1">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            По
          </label>
          <input
            type="datetime-local"
            value={dateTo}
            onChange={(e) => setDateTo(e.target.value)}
            className="w-full px-4 py-2.5 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none transition-all"
            disabled={loading}
          />
        </div>

        <div className="flex gap-2">
          <button
            onClick={handleApply}
            disabled={loading}
            className="px-8 py-2.5 bg-blue-500 text-white font-medium rounded-lg hover:bg-blue-600 transition-colors disabled:bg-gray-300 disabled:cursor-not-allowed"
          >
            {loading ? "Загрузка..." : "Применить"}
          </button>
          <button
            onClick={handleClear}
            disabled={loading}
            className="px-6 py-2.5 bg-gray-200 text-gray-700 font-medium rounded-lg hover:bg-gray-300 transition-colors disabled:bg-gray-100 disabled:cursor-not-allowed"
          >
            Сбросить
          </button>
        </div>
      </div>

      {error && (
        <div className="mt-4 px-4 py-3 bg-red-50 border border-red-200 rounded-lg">
          <p className="text-sm text-red-700">{error}</p>
        </div>
      )}

      <div className="mt-4 flex gap-2 flex-wrap">
        <button
          onClick={() => applyPreset(24)}
          className="px-3 py-1.5 text-sm bg-gray-100 text-gray-700 rounded-lg hover:bg-gray-200 transition-colors"
          disabled={loading}
        >
          За 24 часа
        </button>
        <button
          onClick={() => applyPreset(168)}
          className="px-3 py-1.5 text-sm bg-gray-100 text-gray-700 rounded-lg hover:bg-gray-200 transition-colors"
          disabled={loading}
        >
          За 7 дней
        </button>
        <button
          onClick={() => applyPreset(720)}
          className="px-3 py-1.5 text-sm bg-gray-100 text-gray-700 rounded-lg hover:bg-gray-200 transition-colors"
          disabled={loading}
        >
          За 30 дней
        </button>
      </div>
    </div>
  );
};

export default DateRangePicker;
