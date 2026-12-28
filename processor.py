from importlib.metadata import distribution
import time
import numpy as np
# from base64 import b64decode
from flask import Flask, json, request


app = Flask(__name__)

@app.route('/service/gaussian', methods=['GET'])
def serviceTimeGaussian():
    gaussian_mean = request.args.get('mean', default = 2, type = float)
    gaussian_variance = request.args.get('var', default = 0.5, type = float)
    print(gaussian_mean, gaussian_variance)
    rv = np.random.normal(gaussian_mean, gaussian_variance)
    time.sleep(rv)
    return json.dumps(rv)

@app.route('/service/deterministic', methods=['GET'])
def serviceTimeDeterministic():
    fixed_sleep = request.args.get('fixed', default = 2, type = float)
    time.sleep(fixed_sleep)
    return json.dumps(fixed_sleep)

@app.route('/service/exponential', methods=['GET'])
def serviceTimeExponential():
    exp_scale = request.args.get('mu', default = 0.5, type = float)
    rv = np.random.exponential(1/exp_scale)
    time.sleep(rv)
    return json.dumps(rv)

@app.route('/service/pareto', methods=['GET'])
def serviceTimePareto():
    pareto_alpha = request.args.get('alpha', default = 2.202, type = float)
    pareto_xm = request.args.get('mx', default = 0.181, type = float)
    #(numpy.random.pareto(2.202) + 1) * 0.181
    rv = (np.random.pareto(pareto_alpha) + 1) * pareto_xm
    time.sleep(rv)
    return json.dumps(rv)

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5010, threaded=True)
