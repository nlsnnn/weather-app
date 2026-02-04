import { format, parseISO } from "date-fns";

export const formatTime = (dateString) => {
  try {
    return format(parseISO(dateString), "HH:mm");
  } catch (error) {
    return dateString;
  }
};

export const formatDate = (dateString) => {
  try {
    return format(parseISO(dateString), "dd MMM yyyy, HH:mm");
  } catch (error) {
    return dateString;
  }
};

export const formatDateTimeLocal = (date) => {
  try {
    return format(date, "yyyy-MM-dd'T'HH:mm");
  } catch (error) {
    return "";
  }
};

export const getWeatherIcon = (description = "") => {
  const desc = description.toLowerCase();

  if (desc.includes("clear") || desc.includes("sunny")) return "☀️";
  if (desc.includes("cloud")) return "☁️";
  if (desc.includes("rain") || desc.includes("drizzle")) return "🌧️";
  if (desc.includes("storm") || desc.includes("thunder")) return "⛈️";
  if (desc.includes("snow")) return "❄️";
  if (desc.includes("fog") || desc.includes("mist")) return "🌫️";
  if (desc.includes("wind")) return "💨";

  return "🌤️";
};

export const formatTemperature = (temp) => {
  if (temp === null || temp === undefined) return "N/A";
  return `${Math.round(temp * 10) / 10}°C`;
};

export const formatWindSpeed = (speed) => {
  if (speed === null || speed === undefined) return "N/A";
  return `${Math.round(speed)} км/ч`;
};

export const formatHumidity = (humidity) => {
  if (humidity === null || humidity === undefined) return "N/A";
  return `${humidity}%`;
};

export const formatPressure = (pressure) => {
  if (pressure === null || pressure === undefined) return "N/A";
  return `${pressure} гПа`;
};
