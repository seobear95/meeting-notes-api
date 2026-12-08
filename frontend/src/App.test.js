import { render, screen, waitFor } from '@testing-library/react';
import App from './App';

beforeEach(() => {
  window.fetch = jest.fn(() =>
    Promise.resolve({
      ok: true,
      json: () => Promise.resolve([]),
    })
  );
});

afterEach(() => {
  jest.restoreAllMocks();
});

test('renders the meeting notes app', async () => {
  render(<App />);

  expect(screen.getByRole('heading', { name: /회의록 관리 앱/i })).toBeInTheDocument();
  expect(screen.getByPlaceholderText('제목')).toBeInTheDocument();
  expect(screen.getByPlaceholderText('작성자')).toBeInTheDocument();
  expect(screen.getByPlaceholderText('내용')).toBeInTheDocument();
  expect(screen.getByRole('button', { name: /등록하기/i })).toBeInTheDocument();
  await waitFor(() => {
    expect(window.fetch).toHaveBeenCalledWith('http://localhost:8000/notes');
  });
});
