export function float32ToBase64PCM(float32Array) {
  const buffer = new ArrayBuffer(float32Array.length * 2)
  const view = new DataView(buffer)

  for (let index = 0; index < float32Array.length; index += 1) {
    const sample = Math.max(
      -1,
      Math.min(1, float32Array[index])
    )

    const int16 =
      sample < 0
        ? sample * 0x8000
        : sample * 0x7fff

    view.setInt16(index * 2, int16, true)
  }

  const bytes = new Uint8Array(buffer)
  let binary = ""

  for (let index = 0; index < bytes.length; index += 1) {
    binary += String.fromCharCode(bytes[index])
  }

  return window.btoa(binary)
}


export function playBase64PCM(
  base64Audio,
  audioContext,
  nextStartTime
) {
  const binary = window.atob(base64Audio)
  const bytes = new Uint8Array(binary.length)

  for (let index = 0; index < binary.length; index += 1) {
    bytes[index] = binary.charCodeAt(index)
  }

  const view = new DataView(bytes.buffer)
  const samples = new Float32Array(bytes.length / 2)

  for (let index = 0; index < samples.length; index += 1) {
    samples[index] =
      view.getInt16(index * 2, true) / 32768
  }

  const audioBuffer = audioContext.createBuffer(
    1,
    samples.length,
    24000
  )

  audioBuffer.copyToChannel(samples, 0)

  const source = audioContext.createBufferSource()
  source.buffer = audioBuffer
  source.connect(audioContext.destination)

  const startTime = Math.max(
    audioContext.currentTime,
    nextStartTime.current
  )

  source.start(startTime)

  nextStartTime.current =
    startTime + audioBuffer.duration

  return source
}