import React, { useEffect, useState } from 'react';
import { View, Text, StyleSheet, ActivityIndicator, Dimensions } from 'react-native';
import { WebView } from 'react-native-webview';
import apiClient from '../api';

const VideoPlayerScreen = ({ route }) => {
  const { videoId } = route.params;
  const [videoData, setVideoData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchStream = async () => {
      try {
        // Option A: Backend sends a masked/embed-safe URL
        const response = await apiClient.get(`/video/video/${videoId}/stream`);
        setVideoData(response.data);
      } catch (error) {
        console.error("Error securing stream URL:", error);
      } finally {
        setLoading(false);
      }
    };

    fetchStream();
  }, [videoId]);

  if (loading) return (
    <View style={styles.centered}><ActivityIndicator size="large" color="#000" /></View>
  );

  return (
    <View style={styles.container}>
      <View style={styles.videoBox}>
        <WebView
          source={{ uri: videoData.playback_url }}
          javaScriptEnabled={true}
          domStorageEnabled={true}
          allowsFullscreenVideo={true}
        />
      </View>
      <View style={styles.details}>
        <Text style={styles.title}>{videoData.title}</Text>
        <Text style={styles.instruction}>Playing via Secure Flask Proxy</Text>
      </View>
    </View>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#000' },
  centered: { flex: 1, justifyContent: 'center', alignItems: 'center', backgroundColor: '#fff' },
  videoBox: { width: '100%', height: Dimensions.get('window').width * (9 / 16) },
  details: { padding: 20, backgroundColor: '#fff', flex: 1 },
  title: { fontSize: 20, fontWeight: 'bold', marginBottom: 10 },
  instruction: { fontSize: 14, color: '#888', fontStyle: 'italic' }
});

export default VideoPlayerScreen;