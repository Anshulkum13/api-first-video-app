import React, { useEffect, useState } from 'react';
import { StyleSheet, ActivityIndicator, View } from 'react-native';
import { WebView } from 'react-native-webview';
import apiClient from '../api';

const VideoPlayerScreen = ({ route }) => {
  const { videoId, playbackToken } = route.params;
  const [streamUrl, setStreamUrl] = useState(null);

  useEffect(() => {
    const getStream = async () => {
      try {
        // We send the playback_token as a query param
        const response = await apiClient.get(`/video/${videoId}/stream?token=${playbackToken}`);
        setStreamUrl(response.data.stream_url);
      } catch (error) {
        console.error("Playback Error", error);
      }
    };
    getStream();
  }, []);

  if (!streamUrl) return <ActivityIndicator size="large" style={{flex:1}} />;

  return (
    <View style={styles.container}>
      <WebView 
        source={{ uri: streamUrl }} 
        allowsFullscreenVideo={true}
        javaScriptEnabled={true}
        domStorageEnabled={true}
      />
    </View>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#000' }
});

export default VideoPlayerScreen;