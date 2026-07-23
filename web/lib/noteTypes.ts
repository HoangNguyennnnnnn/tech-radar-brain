// Các LOẠI note (phủ mọi trường hợp PKM) — dùng chung cho menu sidebar + lưới modal.
export const NOTE_TYPES = [
  { key: "basic", icon: "📝", labelKey: "note.basic" },
  { key: "daily", icon: "📅", labelKey: "note.daily" },
  { key: "idea", icon: "💡", labelKey: "note.idea" },
  { key: "task", icon: "✅", labelKey: "note.task" },
  { key: "meeting", icon: "🗣️", labelKey: "note.meeting" },
  { key: "study", icon: "📚", labelKey: "note.study" },
  { key: "research", icon: "🔬", labelKey: "note.research" },
] as const;

// Chỉ mấy loại này mới hỏi tiêu đề (họp/học/nghiên cứu); còn lại tạo tức thì cho nhanh.
export const NEEDS_TITLE = new Set<string>(["meeting", "study", "research"]);
