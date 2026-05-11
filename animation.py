import pygame

class Animation:
    def __init__(self, config):
        self.frames = []
        self.load_frames(config)
        self.animation_speed = config.get("animation_speed", 100)
        self.reverse_loop = config.get("reverse_loop", False)
        self.current_frame_index = 0
        self.last_update_time = pygame.time.get_ticks()

        # Generate sequence of indices
        self.frame_sequence = self._generate_sequence(len(self.frames), self.reverse_loop)
        self.sequence_index = 0

    def load_frames(self, config):
        sheet = pygame.image.load(config["file"]).convert_alpha()
        sheet_w, sheet_h = sheet.get_size()

        rows = config["rows"]
        cols = config["columns"]
        total_frames = config["frames"]

        target_w = config["width"]
        target_h = config["height"]
        scale = config.get("scale", 1.0)

        # Default frame size based on sheet and grid
        default_frame_w = sheet_w // cols
        default_frame_h = sheet_h // rows

        # Ensure target size doesn't exceed default size
        crop_w = min(target_w, default_frame_w)
        crop_h = min(target_h, default_frame_h)

        # Calculate crop offsets (center crop)
        offset_x = (default_frame_w - crop_w) // 2
        offset_y = (default_frame_h - crop_h) // 2

        for i in range(total_frames):
            row = i // cols
            col = i % cols

            # Position of the frame in the sheet
            x = col * default_frame_w + offset_x
            y = row * default_frame_h + offset_y

            # Create a subsurface for the frame (cropped)
            rect = pygame.Rect(x, y, crop_w, crop_h)
            frame = sheet.subsurface(rect)

            # Scale the frame
            if scale != 1.0:
                new_size = (int(crop_w * scale), int(crop_h * scale))
                frame = pygame.transform.scale(frame, new_size)

            self.frames.append(frame)

    def _generate_sequence(self, num_frames, reverse):
        if not reverse or num_frames <= 2:
            return list(range(num_frames))

        # For ping-pong: 0, 1, 2, 3, 2, 1
        forward = list(range(num_frames))
        backward = list(range(num_frames - 2, 0, -1))
        return forward + backward

    def update(self):
        now = pygame.time.get_ticks()
        # Use a loop to handle multiple frame advances if the game lags,
        # and to keep the timing consistent.
        while now - self.last_update_time >= self.animation_speed and self.animation_speed > 0:
            self.sequence_index = (self.sequence_index + 1) % len(self.frame_sequence)
            self.current_frame_index = self.frame_sequence[self.sequence_index]
            self.last_update_time += self.animation_speed

    def get_current_frame(self, flip=False):
        frame = self.frames[self.current_frame_index]
        if flip:
            return pygame.transform.flip(frame, True, False)
        return frame

    def reset(self):
        self.sequence_index = 0
        self.current_frame_index = self.frame_sequence[0]
        self.last_update_time = pygame.time.get_ticks()
