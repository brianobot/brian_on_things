run-local:
	zola serve --open

# Rebuild the branded share copies of the homepage stories (needs ffmpeg + Pillow)
story-shares:
	python3 scripts/story_shares.py
