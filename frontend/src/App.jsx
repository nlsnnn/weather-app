import { useState, useEffect } from "react";
import WeatherCard from "./components/WeatherCard";
import WeatherChart from "./components/WeatherChart";
import DateRangePicker from "./components/DateRangePicker";
import LoadingSpinner from "./components/LoadingSpinner";
import ErrorMessage from "./components/ErrorMessage";
import { weatherAPI } from "./services/api";

function App() {
  const [latestWeather, setLatestWeather] = useState(null);
  const [loadingLatest, setLoadingLatest] = useState(true);
  const [errorLatest, setErrorLatest] = useState(null);

  const [chartData, setChartData] = useState([]);
  const [loadingChart, setLoadingChart] = useState(false);
  const [errorChart, setErrorChart] = useState(null);

  useEffect(() => {
    fetchLatest();
  }, []);

  // Загрузка 50 записей для графика
  useEffect(() => {
    if (latestWeather) {
      fetchRecent();
    }
  }, [latestWeather]);

  const fetchLatest = async () => {
    try {
      setLoadingLatest(true);
      setErrorLatest(null);
      const data = await weatherAPI.getLatest();
      setLatestWeather(data);
    } catch (error) {
      console.error("Ошибка загрузки текущей погоды:", error);
      setErrorLatest(error.message || "Не удалось загрузить данные о погоде");
    } finally {
      setLoadingLatest(false);
    }
  };

  const fetchRecent = async () => {
    try {
      setLoadingChart(true);
      setErrorChart(null);
      const data = await weatherAPI.getRecent(50);
      setChartData(data);
    } catch (error) {
      console.error("Ошибка загрузки истории:", error);
      setErrorChart(error.message || "Не удалось загрузить историю");
    } finally {
      setLoadingChart(false);
    }
  };

  const handleDateRangeApply = async (dateFrom, dateTo) => {
    try {
      setLoadingChart(true);
      setErrorChart(null);

      const fromISO = dateFrom.toISOString();
      const toISO = dateTo.toISOString();

      const data = await weatherAPI.getRange(fromISO, toISO);
      setChartData(data);
    } catch (error) {
      console.error("Ошибка загрузки данных за период:", error);
      setErrorChart(
        error.message || "Не удалось загрузить данные за выбранный период",
      );
    } finally {
      setLoadingChart(false);
    }
  };

  const handleClearRange = () => {
    fetchRecent();
  };

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="container mx-auto px-4 py-8 max-w-7xl">
        <header className="mb-8">
          <h1 className="text-4xl font-bold text-gray-900 mb-2">
            Погода в Альметьевске
          </h1>
        </header>

        <section className="mb-8">
          {loadingLatest ? (
            <div className="bg-white rounded-2xl shadow-sm p-8">
              <LoadingSpinner message="Загрузка текущей погоды..." />
            </div>
          ) : errorLatest ? (
            <ErrorMessage message={errorLatest} onRetry={fetchLatest} />
          ) : latestWeather ? (
            <WeatherCard weather={latestWeather} />
          ) : null}
        </section>

        {latestWeather && (
          <>
            <section className="mb-8">
              <div className="bg-white rounded-2xl shadow-sm p-6">
                <h2 className="text-2xl font-bold text-gray-900 mb-4">
                  Динамика температуры
                </h2>
                {loadingChart ? (
                  <LoadingSpinner message="Загрузка графика..." />
                ) : errorChart ? (
                  <ErrorMessage message={errorChart} onRetry={fetchRecent} />
                ) : chartData.length > 0 ? (
                  <WeatherChart data={chartData} />
                ) : (
                  <p className="text-gray-500 text-center py-8">
                    Нет данных за последнее время
                  </p>
                )}
              </div>
            </section>

            <section className="mb-8">
              <DateRangePicker
                onApply={handleDateRangeApply}
                onClear={handleClearRange}
                loading={loadingChart}
              />
            </section>
          </>
        )}

        <footer className="mt-12 text-center text-gray-500 text-sm">
          <p>Данные обновляются автоматически каждый час.</p>
        </footer>
      </div>
    </div>
  );
}

export default App;
