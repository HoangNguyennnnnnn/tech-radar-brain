---
type: rss-capture
created: 2026-08-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://ngrok.com/blog/probes
published: "Wed, 19 Aug 2026 16:25:37 +0000"
---

# How Kubernetes Probes Work

> Nguồn: https://ngrok.com/blog/probes · 📅 Wed, 19 Aug 2026 16:25:37 +0000

Newsletter RSS 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 I’m going to show you, really show you , how probes work in Kubernetes. How they can make your application more resilient, and how they can help you prevent avoidable mistakes. Like restart loops that take hours to recover from, and dropping requests during rollouts. 
 Every interactive demo in this post uses webernetes , my partial port of Kubernetes to TypeScript. It contains more than 100,000 lines of ported Kubernetes Go code to run a simulated cluster right here in your browser . I verified the behaviour of these demos against k3s and managed to find a bug in Kubernetes! More on that later. 
 What you will learn 
 
 
 The 3 types of probe and what they’re for. 
 How to configure and combine them. 
 How common misconfigurations fail. 
 How probes affect Deployment speed. 
 
 
 A pod without probes 
 I want to run a pod with a single container. Here’s its manifest, pod-a.yaml : 
 pod-a.yaml 
 
 1 apiVersion : "v1" 2 kind : "Pod" 3 metadata : ⋯ 4 name : "pod-a" 5 spec : ⋯ 6 containers : ⋯ 7 - name : "app" ⋯ 8 image : "my-app:latest" 
 
 This image, my-app:latest , spends a few seconds initialising before listening on port 8080. You will see this below when you click restart to send the container a signal, causing it to crash and get started back up by Kubernetes. You can pause or reset any demo at any time. 
 node-1 
 
 
 0 / 2 Restart container Not yet complete. 
 
 
 
 
 
 After the first crash, the container restarts straight away. After the second, Kubernetes imposes a CrashLoopBackOff on it before starting it again. By default this delay is 10 seconds, doubling with each crash up to a maximum wait of 5 minutes. I shortened it to 3 seconds for this demo. 
 In both cases, Kubernetes considers the container Ready as soon as it starts, even though we know it’s not. It’s still doing startup work and not listening on port 8080. 
 Next I’ll add pod-b , which sends a request to pod-a every 2 seconds. Throughout the post, you can think of pod-b as any source of client traffic: an ingress controller, a load balancer, inter-service requests, etc. 
 If you restart pod-a in the demo below while a request is on its way, that request will fail . 
 node-1 
 
 
 
 Cause a request to fail Not yet complete. 
 
 
 
 
 
 From the moment you restart the container until its startup work finishes, requests will fail , even though the container is considered Ready ! This is not what I want. I need Kubernetes to know when pod-a is ready to receive traffic. 
 For this, Kubernetes gives us probes . Probes are periodic checks sent to containers to determine their health. They come in three flavours: 
 Startup probes determine whether my application inside the container has started. 
 Readiness probes determine whether my application is ready to receive traffic. 
 Liveness probes determine whether my application needs to be restarted. 
 It sounds like startup probes are best suited to the problem I showed you in the demos above, so let’s start there. 
 Startup probes 
 Below, I’ve added a startup probe to pod-a.yaml : 
 pod-a.yaml 
 
 1 apiVersion : "v1" 2 kind : "Pod" 3 metadata : ⋯ 4 name : "pod-a" 5 spec : ⋯ 6 containers : ⋯ 7 - name : "app" ⋯ 8 image : "my-app:latest" 9 startupProbe : ⋯ 10 httpGet : ⋯ 11 path : "/startup" 12 port : 8080 13 periodSeconds : 1 14 failureThreshold : 5 
 
 It’s an httpGet probe that sends a GET /startup request to the pod on port 8080. Status codes 200-399 count as a success. This happens every periodSeconds seconds, and is allowed to fail failureThreshold consecutive times before Kubernetes kills the container. This gives my container ~5 seconds to complete its startup work. 
 Kubernetes also supports tcpSocket , exec , and grpc probes. These establish a TCP connection, run a command inside the container, or call the gRPC health-checking protocol to establish container health. You can read about them in the Kubernetes documentation . I’ll be using httpGet throughout this post. 
 
 Probes are sent by a process called the kubelet . Each node in the cluster has its own kubelet, and it’s the kubelet’s job to make sure the right pods are running and being probed for each node. 
 When you restart pod-a below, it now shows as NotReady . Kubernetes is now aware that pod-a hasn’t initialised yet. It only becomes Ready after the first startup probe succeeds. 
 node-1 
 
 
 
 0 / 2 Restart container Not yet complete. 
 
 kubelet kubelet 
 
 
 
 
 NotReady is the default for pods with containers that have a startup probe . However,
even when not ready, pod-b still sends requests to pod-a and those requests still fail during the container’s startup period. This
is because I’ve configured pod-b to send requests directly to pod-a ’s IP address, which
bypasses the readiness mechanism. 
 I'm lying a bit about NotReady 
 
 
 Technically Kubernetes doesn’t have a NotReady condition, it has a Ready condition that can be True , False , or Unknown . I’m referring to it as NotReady because it was shorter than having Ready=True or Ready=False in the demos. 
 
 To fix these failed requests I need to graduate to a more production-grade setup: multiple copies of pod-a with requests load-balanced between them. I’m going to create a ReplicaSet configured to run 2 replicas of pod-a and a Service to load balance between them. 
 replica-set-a.yaml 
 
 1 apiVersion : "apps/v1" 2 kind : "ReplicaSet" 3 metadata : ⋯ 4 name : "replica-set-a" 5 spec : ⋯ 6 # Run 2 copies of the pod defined under `template`. 7 replicas : 2 8 selector : ⋯ 9 matchLabels : ⋯ 10 # Consider pods with this label to be part of this replica set. 11 app : "pod-a" 12 template : ⋯ 13 metadata : ⋯ 14 labels : ⋯ 15 app : "pod-a" 16 spec : ⋯ 17 # The same pod spec from before. 18 containers : ⋯ 19 - name : "app" ⋯ 20 image : "my-app:latest" 21 startupProbe : ⋯ 22 httpGet : ⋯ 23 path : "/startup" 24 port : 8080 25 periodSeconds : 1 26 failureThreshold : 5 
 
 service-a.yaml 
 
 1 apiVersion : "v1" 2 kind : "Service" 3 metadata : ⋯ 4 name : "service-a" 5 spec : ⋯ 6 selector : ⋯ 7 # Load-balance between pods that have this label. 8 app : "pod-a" 9 ports : ⋯ 10 # Send requests to this port on the pods. 11 - port : 80 ⋯ 12 targetPort : 8080 
 
 pod-b will from now on send requests to the DNS name Kubernetes creates for the Service, in this case service-a.default.svc.cluster.local , instead of directly to an individual pod. Kubernetes uses a pod’s Ready condition to include or exclude it from Service load balancing. 
 Below you can click the restart button to crash only the top container . Notice that when the top container is starting up , requests are always sent to the bottom container. When a container is NotReady , it marks the whole pod not ready and it won’t get traffic from any Services it is part of. 
 node-1 
 
 
 
 0 / 2 Restart top container Not yet complete. 
 
 Loading... 
 
 
 
 kubelet kubelet 
 
 
 
 
 Despite this, requests can still fail if they’re in-flight when you restart the top container. This happens because the restart button crashes the container abruptly. It doesn’t get a chance to finish in-flight requests. 
 The better thing to do here is delete the pod and rely on the ReplicaSet to bring up a new one. This is better for 2 reasons: 
 Kubernetes gives pods a 30-second termination grace period by default, which I’ve configured to 2 seconds in this post so you don’t have to wait. When deleted, pods are considered terminating and Kubernetes removes them from any Services they’re part of. They won’t receive any new requests. 
 ReplicaSets don’t count terminating pods as active replicas, so they create replacements as soon as the deleted pod is terminating. 
 Together, graceful termination and the startup probe keep requests away from containers that are starting or stopping. In this next demo, clicking delete won’t cause any requests from pod-b to fail . 
 node-1 
 
 
 
 0 / 2 Wait for containers to be ready Not yet complete. 
 
 Loading... 
 
 
 
 kubelet kubelet 
 
 
 
 
 There’s always a pod ready to service a new request , making it safe to delete pods without interrupting user traffic. 
 How does this grace period actually work? 
 
 
 When you delete a pod, the kubelet first sends a SIGTERM signal to the container, then terminationGracePeriodSeconds later it sends a SIGKILL if the container is still running. The Kubernetes docs on pod lifecycle contain all of the gory details. 
 In this post, my containers are configured to exit 1 second after receiving the SIGTERM . I chose this because I know
it’s long enough for them to finish any in-flight requests. When configuring this on your own pods, make sure you
leave enough time for your longest-running requests to finish. 
 
 
 How to misconfigure a startup probe 
 Earlier I mentioned that I’m giving my pod ~5 seconds to complete its startup work by setting failureThreshold to 5 with a periodSeconds of 1. Choose these values on your own containers carefully. Too little time can cause a container to crash-loop. 
 Setting the failureThreshold below will restart the container with the new value. Set it to 1 or 2 and see what happens. 
 node-1 
 
 
 
 Make pod-a crash loop Not yet complete. 
 
 kubelet kubelet 
 
 failureThreshold 5 
 
 
 
 
 
 After a few restarts, pod-a is put in CrashLoopBackOff . The startup probe never gives the container enough time to start, so this demo crash-loops until you set failureThreshold back to 3 or above. When configuring this for your own containers, choose values that allow for your worst-case startup time. 
 Readiness probes 
 After any startup probe succeeds, readiness probes monitor the container for the rest of its life. Failing a readiness probe marks the container NotReady and removes it from receiving requests for any Service it is part of. 
 I’ve modified pod-a.yaml to have just a readiness probe for now: 
 pod-a.yaml 
 
 1 apiVersion : "v1" 2 kind : "Pod" 3 metadata : ⋯ 4 name : "pod-a" 5 spec : ⋯ 6 containers : ⋯ 7 - name : "app" ⋯ 8 image : "my-app:latest" 9 readinessProbe : ⋯ 10 httpGet : ⋯ 11 path : "/ready" 12 port : 8080 13 periodSeconds : 3 14 failureThreshold : 1 15 successThreshold : 1 
 
 I’m sending it to the /ready endpoint every 3 seconds. After a single failure, the container gets the NotReady condition. Switch /ready in the demo below from 200 to 503 and watch the container become not ready. 
 node-1 
 
 
 
 Wait for pod-a to become ready Not yet complete. 
 
 kubelet kubelet 
 
 /ready 200 
 503 
 
 
 
 
 
 
 Out-of-band probing 
 
 
 Reset the demo above and watch the first few seconds again. Readiness probes are sent way more often than every 3 seconds. What gives? The Kubernetes docs say
this: 
 While a container is not Ready, the readiness probe may be executed at times other than the configured periodSeconds interval. This is to make the Pod ready faster. 
 Wonderfully vague. In the work I did on webernetes I found that there are many things that can trigger these
out-of-band probes. Without going too into the weeds, most updates to the pod while the container is NotReady can trigger an out-of-band probe. Things like updating annotations or status, for example. Many
things can be updating pods that you may not be aware of. 
 Fun to know, but ultimately not something you should rely on in practice. 
 
 
 The demo above sets failureThreshold and successThreshold to 1, but I don’t want a single transient failure to remove my pods from their Services. Below I’ve set the thresholds to 2. Set /ready to 503 again and notice it now takes 2 failures before the container becomes NotReady . 
 node-1 
 
 
 
 Wait for pod-a to become ready Not yet complete. 
 
 kubelet kubelet 
 
 /ready 200 
 503 
 
 
 
 
 
 
 You may notice here that when flipping from ready to not ready, an out-of-band
probe can be fired. This is for the same reasons as before. The pod is NotReady and its status just got updated. 
 By default successThreshold is 1 and failureThreshold is 3. Generally good
defaults that I don’t recommend changing unless you have a great reason. 
 Why do we need startup probes if we have readiness probes? 
 The demos above only use a readiness probe . Probing starts straight away and doesn’t succeed until my container has finished its startup work. This is exactly the job my startup probe was doing, so why do we need both probe types? 
 A few good reasons: 
 Startup probes delay readiness and liveness starting until initialisation is complete. 
 They allow startup to have a separate periodSeconds and failureThreshold , so slow initialisation can be probed more frequently than steady-state readiness and liveness. 
 Repeated startup failures kill the container and apply its restart policy. Readiness failures don’t. A restart could help a stuck container become ready. 
 You can use multiple probes at the same time. For example, I might send a startup probe every second to detect initialisation quickly, then slow down to every 5 seconds for my readiness probe to reduce steady-state probe load on the container and kubelet . 
 pod-a.yaml 
 
 1 apiVersion : "v1" 2 kind : "Pod" 3 metadata : ⋯ 4 name : "pod-a" 5 spec : ⋯ 6 containers : ⋯ 7 - name : "app" ⋯ 8 image : "my-app:latest" 9 startupProbe : ⋯ 10 httpGet : ⋯ 11 path : "/startup" 12 port : 8080 13 periodSeconds : 1 14 failureThreshold : 5 15 readinessProbe : ⋯ 16 httpGet : ⋯ 17 path : "/ready" 18 port : 8080 19 periodSeconds : 5 
 
 Readiness probes don’t start until the startup probe succeeds. I’ve started the demo below
paused so you can see it from the start. Hit the play button when you’re ready, and press reset if you want to start again from the beginning. 
 node-1 
 
 
 
 kubelet kubelet 
 
 /startup 200 
 503 
 
 
 /ready 200 
 503 
 
 
 
 
 
 
 This guarantee, that readiness probes don’t start until startup succeeds, allows me to check startup-specific things in the /startup endpoint. I could make sure initial configs have been loaded, caches have been pre-warmed and so on. In practice, startup probes are less commonly used than readiness probes. It’s nice to know they’re there as an option if I need them, though. 
 If you do find yourself wishing readiness probes could restart containers , though, I have just the thing for you. 
 Liveness probes 
 The final probe type is the liveness probe . This probe works just like the readiness probe , but instead of marking a container NotReady when it reaches its failureThreshold , the liveness probe kills the container. Kubernetes then applies the Pod’s restartPolicy , which defaults to "Always" and means a killed container will be restarted. 
 pod-a.yaml 
 
 1 apiVersion : "v1" 2 kind : "Pod" 3 metadata : ⋯ 4 name : "pod-a" 5 spec : ⋯ 6 containers : ⋯ 7 - name : "app" ⋯ 8 image : "my-app:latest" 9 startupProbe : ⋯ 10 httpGet : ⋯ 11 path : "/startup" 12 port : 8080 13 periodSeconds : 1 14 failureThreshold : 5 15 livenessProbe : ⋯ 16 httpGet : ⋯ 17 path : "/live" 18 port : 8080 19 periodSeconds : 2 20 fail
