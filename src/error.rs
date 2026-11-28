use std::fmt;

/// An error that aborts a materialization.
///
/// It carries a human-readable message that the CLI prints to standard error.
#[derive(Debug)]
pub struct Error {
    message: String,
    endpoint_failure: bool,
}

impl Error {
    pub fn new(message: impl Into<String>) -> Self {
        Self {
            message: message.into(),
            endpoint_failure: false,
        }
    }

    pub(crate) fn endpoint(message: impl Into<String>) -> Self {
        Self::new(message).mark_endpoint_failure()
    }

    pub(crate) fn mark_endpoint_failure(mut self) -> Self {
        self.endpoint_failure = true;
        self
    }

    pub(crate) fn is_endpoint_failure(&self) -> bool {
        self.endpoint_failure
    }
}

impl fmt::Display for Error {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        f.write_str(&self.message)
    }
}

impl std::error::Error for Error {}

/// Result specialized to [`Error`].
pub type Result<T> = std::result::Result<T, Error>;
