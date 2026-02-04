import {
  formatDate,
  formatTemperature,
  formatWindSpeed,
  formatHumidity,
  formatPressure,
  getWeatherIcon,
} from "../utils/formatters";

const WeatherCard = ({ weather }) => {
  if (!weather) return null;

  const icon = getWeatherIcon(weather.description);

  return (
    <div className="bg-white rounded-2xl shadow-sm p-8 mb-6 transition-all hover:shadow-md">
      <div className="flex items-center justify-between mb-6">
        <h2 className="text-2xl font-semibold text-gray-800">Текущая погода</h2>
        <span className="text-sm text-gray-500">
          {formatDate(weather.timestamp)}
        </span>
      </div>

      <div className="flex items-start gap-8">
        <div className="flex items-start gap-4">
          <span className="text-6xl" role="img" aria-label="weather icon">
            {icon}
          </span>
          <div>
            <div className="text-6xl font-light text-gray-900">
              {Math.round(weather.temperature)}°
            </div>
            <div className="text-lg text-gray-600 mt-2">
              Ощущается как {formatTemperature(weather.feels_like)}
            </div>
            {weather.description && (
              <div className="text-base text-gray-500 mt-1 capitalize">
                {weather.description}
              </div>
            )}
          </div>
        </div>

        <div className="flex-1 grid grid-cols-2 gap-4 ml-auto max-w-md">
          <div className="bg-gray-50 rounded-xl p-4">
            <div className="text-sm text-gray-500 mb-1">Влажность</div>
            <div className="text-xl font-medium text-gray-900">
              {formatHumidity(weather.humidity)}
            </div>
          </div>

          <div className="bg-gray-50 rounded-xl p-4">
            <div className="text-sm text-gray-500 mb-1">Ветер</div>
            <div className="text-xl font-medium text-gray-900">
              {formatWindSpeed(weather.wind_speed)}
            </div>
          </div>

          <div className="bg-gray-50 rounded-xl p-4">
            <div className="text-sm text-gray-500 mb-1">Давление</div>
            <div className="text-xl font-medium text-gray-900">
              {formatPressure(weather.pressure)}
            </div>
          </div>

          <div className="bg-gray-50 rounded-xl p-4">
            <div className="text-sm text-gray-500 mb-1">Обновлено</div>
            <div className="text-sm font-medium text-gray-900">
              {formatDate(weather.timestamp || weather.created_at)}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default WeatherCard;
